# abstraction-experiment/

Read experiments/CLAUDE.md first for shared conventions.

Successor to gym-experiment, ran 2026-08-04 to 08-05. `src/` began as a
**byte-faithful copy** of gym-experiment's `src/` -- architecture.md opens
with the proof (identical events/truth/ontology on an 800-tick smoke,
verified by `cmp`; after interfaces were extended, all 15,265 event lines
identical once new default-valued fields are stripped). Preserve that
lineage claim: never modify experiments/gym-experiment/, and when you change
something here, ledger it.

## What it tested

The abstraction mechanism (hoist / inherit / override / devolve / adopt /
evict) and the shadow-monitor mechanism (always-on paired sequential tests
certifying merges, splits, dissolutions), integrated with the base spine.
Faithful to four sources: emergent-concepts.tex + research/author-rulings.md,
research/matching-clean-room/architecture-spec.md,
research/abstraction-mechanism-draft.md, research/shadow-monitor-merging-draft.md.

The author's stated ideal: long runs acquire and match concepts and contexts,
abstract them, match at the correct level, inherit from parents, "and -- of
paramount importance -- the entire structure is stable and accurately
predicts behavior."

## Governance -- this campaign is stricter than gym's, respect it

- **kpi-charter.md** pre-registers 28 KPIs (K1-K28) across ACQ / SPINE /
  LEVEL / STRUCT / CONSOL / MONITOR / STAB, Tier-1 (gate) vs Tier-2
  (diagnostic), with verdicts PASS / FAIL / UNDERPOWERED / PRECONDITION-EMPTY
  / NOT-EXERCISED. The last two **never convert to PASS**.
- **The do-it/don't-fake-it pairing table** (charter section 4): every
  "mechanism acts" PASS is unquotable without its counterpart. "Duplicates
  consolidate" needs "distinct pairs survive"; "individual purity high" needs
  kind recovery in the *same* runs, because purity via never abstracting is
  unquotable. Do not quote half a pair.
- **Two HEADLINE KPIs**: K7 (kind recovery through the hierarchy must beat
  appearance k-means -- the exact test the flat build failed 4/4) and K25(i)
  (first-encounter transfer vs the B-FLAT ablation, provenance-verified).
- **Waves are registered before launch** via a JSON manifest
  (`waves/*-manifest.json`) with pre-derived clocks that `src/kpi.py`
  re-derives at scoring time; a mismatch is an F-8 charter violation.
- **B-FLAT twins**: every scored run has an ablation twin with abstraction
  and pair monitors disabled (= the carried gym learner) as the control.
- **Fidelity is a blocking gate**: an adversarial agent validates the
  implementation against all four sources before runs proceed. Note it
  **passed at R3, then was retroactively reopened** by wave-1 evaluation,
  which found the prediction-L4 inheritance rung was an unledgered stub.
  Re-passed at R5. The fidelity claim is qualified by a demonstrated gate miss.
- **modification-ledger.md** distinguishes a FILLING (source left the decision
  open) from a MODIFICATION (a described algorithm changed), each with
  MOTIVATION / WHY IT SHOULD WORK / HOW IT WORKS / STATUS, sha256-frozen per
  wave. Roughly 60 fillings and 10 modifications. Unlike gym's blanket "NO
  INVENTION," modifications to existing mechanisms are permitted here --
  new mechanisms are not.

## Results: split

**Confirmed:**
- **Certified full-merge reachability closed POSITIVE** -- the theory's
  sharpest falsification candidate. On the purpose-built supplyproven world,
  2 of 2 true-duplicate pairs merged on both seeds; per-stream counts at
  certification were 27-43, bracketing the predicted ~27-event clock. The
  routes-off control also merged 2/2, which is what establishes the merges
  are the original mechanism's rather than the fixes'.
- **Zero false merges, ever**, across every scored run of every wave.
- **K11 exactly-once inheritance**: zero unlawful multi-holder states on all
  eight scored runs of the final wave -- the campaign's first full-matrix
  Tier-1 PASS. Wave-1's apparent violations traced entirely to gaps in the
  audit's enumeration of lawful origins, not to the mechanism.
- Inheritance is real and predictive: 33.7% of channel emissions inherited on
  the rotation world (rising), 34.8% -> 59% late on the resampling world; 349
  of 576 post-tick-200 first appearances emitted inherited-provenance
  predictions on their first tick.
- First clean directive-6 context win (+843/-340, p=0.0000) on threetier-hard.

**Failed:**
- **Honest hierarchy never forms.** Zero parents in ~95,000 ticks on the
  three-level world; 58 of 58 consolidation fires at the 8k re-check were
  starved deferrals. The cause is **commit-routing starvation** and it is
  internal, not world-side (supply is adequate on 143-152 pairs per run):
  argmax commits every token to the winner, so the runner-up's monitor stream
  stays empty and the one-sided-evidence cap defers forever. The report's own
  line: "the honest selector is honest all the way to paralysis."
- **K7 never reversed: 14/14 cumulative loss.** Mule projection regressed
  below the flat twin. Wave 1 GC ARI 0.006 vs k-means 0.627 -- below its own
  flat twin's 0.363.
- **Context acquisition flood**: ~1,400-1,500 births per 2,000 ticks,
  non-decaying, 11,000-12,000 live contexts for 4 true labels. Convicted at
  closeout as a cold-start chain: 83.8-86.3% of births displace an incumbent
  born the previous tick; median incumbent tenure at mid-spell birth is 1 tick.
- **Verdict layer closes by attrition**: the modal pair-monitor outcome for
  every ground-truth pair class is an attrition closure, not a verdict; false
  dissolutions 60-619 per run against budgets under 40. The
  dissolution-over-fire half remains OPEN.
- **Transfer crossover**: the one statistically clean n=1 win is refuted as an
  inheritance result by its own counterfactual. Closeout convicted the
  handoff -- override births assert own transforms at a median of 11
  observations and then underperform both the inherited tier and the flat twin.
- **Record-route hierarchy theater**: with the monitor route starved, the
  permissive reversible route became the only formation engine and its
  structure is measurably wrong (cross-kind-spurious parents 99 vs a 38.4
  budget; depth 5-9 vs a true 1+1).

Bottom line as written: "every instrument that was actually fed behaved as
the theory says. Every failure is a starving or a flooding of those
instruments."

## The R14 retraction -- know this before quoting any hierarchy result

The runner-up variant's celebrated threetier "kind parent" was found
**oracle-invalid**: it sat over a same-object re-encounter pair. So **no
build on any route has formed a genuine two-individual kind parent.** This is
the single largest retraction in either campaign.

Also corrected in place: the evidence base disagreed with itself on the
pre-cure SHARED-certificate count (an audit said zero; recount says 551-563).

## Debts -- never asked, not failed

K13 (re-hoisting responsiveness) was **never exercised in either wave** --
the late-shared-channel plant world was never built, so the vision's ongoing
re-hoisting clause "has never once been exercised: not passed, not failed,
never asked." K8 (occlusion level-correctness) never ran. Regime-birth
latency and wall-cancellation variants never ran. The charter's seed matrix
was never filled (the 100k row missed by 5.4% at 94,641; 4-seed rows and the
resampling long horizon are owed). Full merge is validated on exactly one
purpose-built world. These accumulate toward UNTESTED, which blocks the VALID
verdict under W-4. The never-built probe worlds are described in the report
as a resourcing failure, not a design choice.

## Where things are

- `mission-brief.md` -- the claim and the four sources (start here).
- `kpi-charter.md` -- the 28 KPIs, the pairing table, the VALID/DISPROVEN
  conditions. Read before interpreting any result.
- `registry.md` -- status document.
- `architecture.md` -- the byte-identity baseline proof and what is amended
  from gym's architecture.md (which carries over for everything else).
- `modification-ledger.md` -- every FILLING and MODIFICATION.
- `final-report.md` + `final-report-review.md` -- verdict and its critique;
  section 4.9 holds ten of the twelve author decisions.
- `implementation-walkthrough.md` + `-reviews.md` -- how the code works.
- `audits/`, `runs/` (271 dirs), `waves/`, `proposals/`, `kpi-proposals/`.
- `src/` -- gym's modules plus `hierarchy.py`, `shadow_monitors.py`,
  `sidecars.py`, `kpi.py`, `pair_monitors.py`. Code ownership was split
  across five implementers under "NO TWO IMPLEMENTERS SHARE A FILE" with
  `interfaces.py` frozen.

## Gyms

Carries gym-experiment's five, and adds `threetier.py` (a true 3-level
individual -> kind -> super-kind hierarchy with per-level channel templates),
`threetier_hard.py`, `threetier_wallhalf/walldouble.py` (regime variants), and
`supplyproven.py` (six static objects, two kinds, attention rotating on a
fixed 48-tick cycle, per-channel offsets deliberately inside the band so
supply is provable at design time -- this is the world that closed full-merge
reachability).

## Implementation notes beyond gym's

- Inherits gap 0 from experiments/CLAUDE.md: `Concept.feature_edges` is the
  matched structure, which the author's 2026-08-07 ruling excludes. This bears
  directly on the hierarchy results -- with no FeatureGroup layer, appearance
  variants of one kind had nowhere to go except into separate Concepts, so
  some of what was asked of abstraction here may belong one level lower.
  Consider it when reading the 14/14 K7 loss and the merge-refusal findings.
- The ledger gains a per-parent localized-novelty sub-ledger (`_parents`,
  `p_new_under`, `on_child_created`, `apportion_to_parent` in `graph.py`),
  where a hoist parent takes half of each child's decayed mass.
- FILL-1 added an encounter layer (`Track.encounter_start_tick`,
  `_close_encounter`, `_enc_id`, `scene.encounter_ends`) -- but
  `scene.encounter_ends` **has no callers**, and encounter close generates no
  attendance event, so the encounter and attendance boundaries have silently
  diverged. See experiments/CLAUDE.md gap 1.
- `hierarchy.descent_bound` is a genuine admissible bound-and-verify prune --
  the only pruning in the system. It prunes descent within a hierarchy, not
  the root-level scan, and falls back to +inf when no Hierarchy is attached.
- A known clock bug: the four re-arbitration ledger calls advance the shared
  ledger clock but not `self._att_clock`, so edge statistics decay on a
  measurably slower clock than ledger masses (observed drift 772 vs 773,
  8099 vs 8263, 869 vs 900).
- Merge Lambda includes features and behavior but **not relations**
  (`lam_families["relation"] == 0.0` by construction) -- a real shortfall
  against spec 8.3, instrumented rather than hidden.

## Status

Closed at R14 with a twelve-item author-decision queue; "nothing on this list
is further measurable without a ruling."

## Claude Session History

- Past Claude Code sessions for this project (transcripts, subagent logs, workflows, memory) are archived in ./.claudehistory/. Look there for context from earlier work. Synced by ~/bin/claude-history-sync.sh.
