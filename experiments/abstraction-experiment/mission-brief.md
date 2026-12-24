# Abstraction + Shadow-Monitor Experiment -- Mission Brief

2026-08-04. Author-commissioned campaign. Read this before any work here.

## Goal

Prove or disprove the abstraction and shadow-monitor mechanisms as an
integrated whole with the base theory. The experiment must be a FAITHFUL
implementation of the theory as written:
  1. emergent-concepts.tex as amended by research/author-rulings.md
  2. research/matching-clean-room/architecture-spec.md
  3. research/abstraction-mechanism-draft.md
  4. research/shadow-monitor-merging-draft.md (+ the three
     research/shadow-monitor-notes-*.md workbooks where the draft defers)

IDEAL OUTCOME (the author's words): long runs successfully acquire and match
concepts and contexts; successfully abstract concepts and contexts, matching
at the correct abstraction level and inheriting from parents; and -- of
paramount importance -- the entire structure is stable and accurately
predicts behavior.

## Binding rules (author directives)

1. NO NEW MECHANISMS OR EXTENSIONS to the theory. Modifications to the
   matching, acquisition, prediction, monitor, or abstraction mechanisms ARE
   permitted, but every modification MUST be recorded in
   modification-ledger.md (see format below) and included in the final
   report so the author can decide whether to adopt it into the theory.
   Where a source document leaves a decision open (its decision registers),
   fill with the smallest reasonable choice and record it in the ledger as a
   FILLING (distinct from a MODIFICATION).
2. KPIs are defined FIRST by an adversarial workflow and recorded in
   kpi-charter.md; all pass/fail judgments use that charter.
3. SMALL RUNS FIRST: debug and review new mechanisms on small runs before
   any large experiment.
4. FIDELITY GATE before experiments: an adversarial agent validates the
   implementation against the four sources -- it must not omit ANY node or
   edge species of the ontology; the math and statistics must be as
   represented or intentionally modified (ledger); the algorithms as
   described or intentionally modified (ledger). Runs proceed only on PASS.
5. EXPERIMENT WAVES: run in the copied gyms or create new gyms to probe
   suspected weaknesses. Each wave reports PASS/FAIL, final KPIs, and
   debugging information. Waves may run in parallel. ALL evidence is
   retained (runs/ with events, ontology dumps, analysis; audits/ with
   judgments).
6. ADVERSARIAL EVALUATION after each wave: an adversarial agent determines
   pass/fail against the charter. On FAIL it must identify WHY and list
   remediation options -- taking a broad perspective and trying all known
   routes before ever concluding no path exists. Every proposed remediation
   documents: its MOTIVATION, WHY it is believed to remediate the problem,
   and HOW it should work. Remediations may be attempted in parallel.
   Judgments are retained in audits/.
7. STOPPING CONDITION: iterate creation/revision rounds against critic
   rounds until the adversarial critic declares either (a) the theory is
   DISPROVEN (after exhausting remediation routes) or (b) the mechanisms
   are VALID per the charter. Do not stop before one of those.
8. FINAL REPORT (final-report.md): self-contained (no cross-references
   needed to understand it); states what parts of the theory work; issues
   ranked by priority, each with a description, a NARRATIVE EXAMPLE that
   makes the issue concrete, and potential next steps for the issue and the
   theory; focuses on WHY things succeeded or failed, not HOW that was
   determined; easy to read so decisions can be made quickly.

## Infrastructure

- This folder is the project. Copy liberally from
  experiments/gym-experiment/ (src/, gyms, harness, analysis, probes);
  NEVER modify experiments/gym-experiment/ itself (it is the previous
  campaign's evidence record).
- The previous campaign's conventions carry over unless the charter says
  otherwise: ASCII only everywhere; deterministic seeded runs; detached
  launches (setsid) with polling for long runs; PYTHONHASHSEED=0 for replay
  probes; numpy-only Python; ports 9000-9099 if ever needed; never edit
  emergent-concepts.tex or anything in research/; never git add/commit/push.
- No tuned thresholds anywhere. Every constant must be owned by a documented
  convention in the sources or a ledger entry.
- modification-ledger.md format, one entry per item:
  [MOD-n | FILL-n] <mechanism> -- <what changed vs the documents>
    MOTIVATION: <what problem prompted it>
    WHY IT SHOULD WORK: <the argument>
    HOW IT WORKS: <the mechanism, exactly>
    STATUS: <proposed | implemented | validated-in-wave-X | rejected>

## Roadmap

R1 KPI charter (adversarial) -> R2 implementation + small-run debug ->
R3 fidelity gate -> R4+ experiment waves <-> adversarial evaluation <->
parallel remediation, iterating to the stopping condition -> final report.

registry.md tracks wave-by-wave status, open issues, and blocked routes,
in the style of the previous campaign.
