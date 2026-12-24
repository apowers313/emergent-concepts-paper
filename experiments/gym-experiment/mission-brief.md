# Gym Experiment Mission Brief

2026-07-31. Read this before doing any work in tmp/gym-experiment/.

## Goal

Empirically prove or disprove that the clean-room matching/acquisition/prediction
architecture works. "Works" means: starting from an empty ontology, the learner
correctly acquires Concepts and Contexts as part of an ontology that (a) remains
stable over tens of thousands of environment steps and (b) is successfully used
to predict next steps.

FAILURE modes (any one of these = the approach fails as implemented):
- Collapse: all or most features/objects aggregate into a single Concept.
- Explosion: far more Concepts created than ground-truth object kinds warrant,
  and the creation rate does not fall over time.
- Prediction failure: predictions are rarely successful even late in training.
- Structural unusability: the ontology's structure stops supporting prediction
  (e.g. contexts never re-match, transforms never selected, monitors fire
  constantly, matching cost explodes).

## The architecture under test

Source of truth: tmp/matching-clean-room/architecture-spec.md (14 sections;
Section 0 is a one-page overview; Section 2 is the main loop tick-by-tick;
Section 11 is the constants ledger). Secondary: tmp/matching-clean-room/00-summary.md.
Framework background: emergent-concepts.tex (read-only; NEVER edit it).

Core spine (for orientation; the spec is authoritative):
- Beta presence edges (criteriality a/(a+b)) and Normal-Gamma value edges
  (Student-t predictive) on Concept-Feature structure; fold-in birth (a,b)=(2,1),
  NG founding (x, 1, 1, sigma_f^2).
- Matching = one argmax over {existing candidate Concepts} u {a reserved
  generative novelty hypothesis = exactly the structure one-shot acquisition
  would create}. Symmetric scoring: present features score log(crit/q_f) +
  value-density ratio; expected-but-absent score log((1-crit)/(1-q_f));
  unknown-to-both cancel. Background base rates q_f live as counters on
  Feature nodes; innate value base measure = Uniform over extractor range.
- Novelty prior: decayed first-attendance Good-Turing p_new = (N1+1)/(n+2);
  incumbents get tempered, floored usage priors.
- Acquisition = the novelty hypothesis winning the argmax; the acquired
  structure IS the winning hypothesis's posterior. Smallest-structure-first
  ladder (edge < transform < concept < context).
- Contexts aggregate Relationship nodes (no direct Concept-Context membership
  edge); context matching includes relationship presence AND value; contexts
  re-match as themselves (ruling #10).
- Prediction: transforms keyed to (Concept, Context); bold argmax selection;
  six-rung fallback ladder ending in the persistence transform.
- Per-instance prediction monitors: e-process accumulation, firing boundary
  W >= log(1/alpha_r), firing reopens identity -> re-arbitration
  (retain/reassign/bifurcate).

Fidelity rule: implement what the spec says, including its constants ledger.
Where the spec is ambiguous or silent, make the smallest reasonable choice and
RECORD it in tmp/gym-experiment/implementation-choices.md. Do not silently add
tuned thresholds; the theory's central claim is that there are none.

## Key metrics (log per 1000-step window and cumulative)

- concept_creation_rate: new Concepts per 1000 steps (should fall over time).
- context_creation_rate: same for Contexts.
- concept_count / context_count over time.
- matching_success_rate: fraction of attended instances whose matched Concept
  is ground-truth-correct (majority-label purity mapping, plus adjusted Rand
  index of instance->Concept clustering vs ground-truth kinds).
- context_matching_rate: fraction of scenes whose matched Context is the
  ground-truth situation type (same purity treatment).
- prediction_success_rate / prediction_failure_rate: fraction of emitted
  predictions that verify vs fail at the next observation (define the
  verification tolerance from extractor noise floors, not a tuned constant;
  record the definition).
- monitor_fire_rate, bifurcation_count, merge_count.
- ontology usability: mean matching cost per step (candidate set size), and
  purity/ARI trend over time (stable or improving = usable).

## Ground rules for all agents

- Everything lives under tmp/gym-experiment/. Disposable experiment code:
  optimize for fidelity and readability, not engineering polish. numpy-only
  Python 3.10 preferred (gymnasium is NOT installed; network installs may not
  be available).
- ASCII ONLY in all files and output. No Unicode anywhere.
- Never edit anything outside tmp/gym-experiment/ except reading references.
  NEVER edit emergent-concepts.tex or anything in research/.
- Never run git add/commit/push. Never sudo. Ports 9000-9099 only if a server
  is ever needed.
- Determinism: seed all RNGs; runs must be reproducible.
- Long runs: write metrics as JSONL to tmp/gym-experiment/runs/<run-id>/ so
  analysis agents can read them without re-running.

## Experiment protocol (AMENDED by author directives, 2026-08-01)

AUTHOR DIRECTIVES -- binding on all rounds from round 5 on:
1. SMALL RUNS FIRST: before any large experiment, run small runs (1-3k ticks)
   to catch implementation bugs. Large runs launch only after small runs are
   clean and their metrics sanity-checked.
2. TEX-CONSISTENCY GATE: before launching any experiment, an ADVERSARIAL
   agent compares the experiment (learner structures, mechanisms, scoring,
   and gym assumptions) against emergent-concepts.tex (as amended by
   research/author-rulings.md) and reports consistency. Runs proceed only on
   PASS; any deviation must be either remediated or explicitly recorded as an
   author-facing waiver in implementation-choices.md BEFORE launch.
3. FIDELITY IS PART OF THE PROOF: dropping tex structures (e.g. the episodic
   timeline, ruling-#11 Relationship aggregation) is a substantial failure to
   prove out the approach even if metrics look good. Such flaws must be
   remediated and prior experiments re-run before moving on.
4. SCOPE: the experiment covers prediction, matching, and acquisition only.
   Kind acquisition is part of abstraction -- in scope for the theory, OUT of
   scope for this experiment (author ruling 2026-08-01).
5. NO INVENTION (author directive, 2026-08-01): Do NOT invent new mechanisms,
   algorithms, or theories. The experiment exists to prove or disprove the
   theory AS WRITTEN (emergent-concepts.tex as amended by author-rulings.md,
   plus tmp/matching-clean-room/architecture-spec.md). Where the theory as
   written is deliberately open, fill with the SMALLEST recorded choice; where
   it FAILS, capture the failure with evidence and report it in the final
   report as a follow-up item for the theory -- do not fix it by design work.
   Mechanisms already invented during rounds 3-5 (the F1-A context detector
   birth route, scene-level context edges, the context-tier merge backstop and
   its support rules) are hereby reclassified as PROTOTYPE EVIDENCE for the
   follow-up report: they may not run in headline experiments. Headline runs
   use the theory-as-written configuration.
6. CONTEXT SUCCESS CRITERION (author, 2026-08-01): the point of a context is
   to differentiate transforms. Context-tier success is measured by
   context-conditioned prediction improvement (e.g. night-tick motion
   channels under split vs pooled contexts), NOT by agreement with
   observer-labeled situation types.

1. Gyms: at least two environments of genuinely different character, each with
   ground-truth object kinds, situation types, relations, and dynamics known to
   the harness (for scoring) but NEVER exposed to the learner. The learner sees
   only extractor features (continuous values with noise + presence), per
   attended object, plus relation measurements between attended objects.
2. Runs: tens of thousands of steps (target 20k-50k per gym). Multiple seeds.
3. Every run produces metrics JSONL + a final ontology dump (JSON) for audit.
4. Adversarial audit of every result: was the test valid, sufficiently complex,
   and do the metrics show success or failure? Auditors do not take the
   implementer's word; they read the logs and the ontology dumps.

## Iteration discipline (registry protocol)

- tmp/gym-experiment/registry.md: explicit registry of approach families,
  grouped by MATHEMATICAL idea, not wording. Every attempted variant gets an
  entry: family, mechanism, status (active / blocked / superseded / succeeded),
  evidence (run ids, metric numbers), and what would unblock a blocked route.
- A blocked route gets new agents only for a materially new mechanism,
  invariant, or construction.
- Most refinement agents must NOT be told the currently favored approach;
  they get the failure evidence and the spec, and propose independently.
- Never conclude failure of the THEORY from a bug: auditors must distinguish
  implementation defects from architectural defects. Fix bugs first, then
  judge the architecture.
