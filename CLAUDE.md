
## Claude Session History

- Past Claude Code sessions for this project (transcripts, subagent logs, workflows, memory) are archived in ./.claudehistory/. Look there for context from earlier work. Synced by ~/bin/claude-history-sync.sh.

## Committing

- Commit and push only when I ask for it in the conversation.
- Commit as me, signed with the Claude key. No attribution trailers.
- Overleaf is connected to this repository and reads `main`. Work is committed on the
  `workspace` branch. Nothing is merged or pushed from `workspace` to `main`; `main`
  changes only through Overleaf.

## Terminology

- The paper's defined terms are my vocabulary. Use them exactly and never replace one with an
  everyday word: Feature, FeatureGroup, Concept, Context, ContextRelationship, Transform, Delta,
  Action, Significance, PresenceEdge, ValueEdge, Episodic Timeline, Prediction Monitor,
  feature extractor, saliency, abstraction, reification.
- These terms are exempt from the "plain words" rule. They are the plain words for this project.
- A new word reads to me as a new object in the architecture. Before naming any part of the
  architecture, check whether the paper already names it.
- If something truly has no name, say so in so many words ("the paper has no term for this; I
  will call it X"), define it once, and keep marking it as yours until I adopt it.
- When describing other code (ROC, knitwork), give its identifier and the paper's term for it.
- A code identifier (knitwork, ROC) is not vocabulary. Name it at most once, in backticks, beside
  the paper's term, then use only the paper's term.
- Words that are NOT the paper's. Never use the left-hand word on its own. Add each one I catch.
  - candidate -> FeatureGroup (knitwork's `candidates`)
  - sighting -> FeatureGroup
  - arm -> experiment (knitwork's `arm`)
- Notes, memory files and session summaries use the paper's terms. Never record a word of
  Claude's as something I said.
- A reply that uses a word of Claude's own for any part of the architecture lists those words
  on one line: "My words: X = ..., Y = ...".

## How we agree on what is built

Agreed 2026-12-22. The wording below is Claude's; my words were "the lighter way seems good."
It replaced approval documents, which I rejected: obscure language, decisions asked about
things that do not matter and not about things that do, slow and long to review.

- The paper is the agreement, together with the working copy below, which records what I have
  decided since the paper was last edited. Build what they say and nothing else. Never write
  any other document for me to approve.
- Engineering is Claude's to decide: files, runs, logs, tests, names, tooling. Never bring it
  to me.
- Come to me only for a gap in the paper that stops a piece of the build. One question per
  message, a few lines, in the paper's words, with numbers and a recommendation. No answer
  means that piece is not built.
- Show me an example, not a description: a few lines of what the agent would do, in Features
  and Deltas with numbers. If the example looks wrong to me, the build is wrong.
- Long material (reviews, traces, lists matching code to the paper) is read by an independent
  checker. I see only the exceptions.
- No word the paper lacks and I have never typed.
- .claude/hooks/check_reply.py checks a message against the countable parts of this: a word
  from the list under Terminology, an internal id or code identifier outside backticks, a
  non-ASCII character, or a message that asks me for something and runs over 400 words or
  holds more than one question. Before sending a message that asks me for something, pipe
  the draft through it and fix what it reports. If .claude/settings.local.json has a Stop
  hook that runs it, it also runs by itself on every final message, forces one rewrite, and
  logs each refusal in .claude/hooks/refusals.log; Claude may not add that hook itself. It
  cannot judge a new name made of ordinary words, or whether a question is the right one;
  those I catch.
- No experiment is started before we have talked about what it is meant to fix. Say what it
  is expected to change in prediction or surprise, and why, and wait for my go-ahead. A
  build is not started in the same message that first shows me its example. My words,
  2026-12-23: "let's talk about the potential solutions before blindly jumping into
  experiments that don't help."
- Root cause first. No fix is proposed, and no go-ahead for one is asked, before we have
  agreed on the root cause. My words, 2026-12-24: "let's talk and identify the root cause
  and solution before you jump into fixing".
- When I catch a relapse, add the case the same day to the Terminology list or to that
  script, so the same one cannot happen twice.

## The working copy: emergent-concepts-wip.tex

Started 2026-12-23 at my request: "maybe we should start a new document that you can edit to
record our decisions and design."

- emergent-concepts.tex is mine. Claude never edits it. emergent-concepts-wip.tex is the copy
  Claude edits. It follows the paper's outline. Black text is the paper, reworded with no
  change of meaning. Blue (\dec) is a decision of mine the paper lacks, with my verbatim words
  and the date in a footnote. Orange (\expt) was decided for an experiment only. Highlighted
  (\open, \hl) is not decided.
- My requirements for it, verbatim:
  - the document MUST follow the same outline as the existing paper
  - fill out the pseudocode in the appendix
  - use .claudehistory to fill out decisions I have already made, including decisions that are
    "experimental only"
  - the document MUST be kept in sync with our latest experiments
  - the document MUST use normalized terminology. an appendix MUST contain all the terms and
    their definitions. you MUST NOT invent or use synonyms or terms we haven't agreed on.
  - the paper SHOULD be concise and easy to read
  - you MAY rewrite the existing prose to be easier to read provided that you don't change the
    meaning
  - MUST continue to use the acquisition and sculpting mechanisms
  - MUST continue to use the graph
  - MUST follow our principles outlined at the beginning of the paper
- When I decide something in a conversation, write it into the working copy the same day: my
  verbatim words, the date, and a statement that says no more than I said. Search the working
  copy first; do not ask me something it already records.
- State less when in doubt. A question of mine is not a decision (highlight it as open). A
  trial, a short-term hack, a bug report about one run, or a remark about a test world is
  experiment only. Keep my hedges. Never add a clause that came from a Claude message.
- When an experiment changes what it implements, update the Experiment Status appendix the
  same day.
- Before building anything that touches the agent's reasoning, the working copy must already
  say it in black or blue. Orange text may be built only as an experiment. Highlighted text
  is a question for me, asked one at a time.
- Use no word for a part of the architecture that is not in the Terms appendix.
- The design text (black and blue) names no test world, not even to exclude one. My words,
  2026-12-23: "excluding NetHack should not include notes about excluding NetHack". A test
  world is named only in orange text and in the Experiment Status appendix.
  check_wip.py fails on one anywhere else.
- After every edit run `python3 tools/working-copy/check_wip.py`. It must end "0 checks
  failed": every quote of mine verbatim in a message I typed on that date, the outline equal
  to the paper's, the terms, the citations, and a clean compile. The record of my decisions
  that the first version was built from is tools/working-copy/decisions.json (my verbatim
  words, timestamps, and what each was taken to mean).

## Generality

Added 2026-12-22 after a review found knowledge of NetHack and of a grid, and mechanisms the
paper lacks, throughout the agent's reasoning (knitwork/campaigns/prediction/generality-review/).

- The algorithm is generic. The agent's reasoning uses ONLY the elements of the graph laid out
  in the paper, and never anything specific to NetHack or to any other test world. My ruling,
  2026-12-22: "our algorithm MUST be generic and MUST only reason on the elements of the graph
  laid out in the paper. it MUST NOT use NetHack specific items for reasoning."
- Knowledge of a world lives in exactly two places: feature extractors (before Features exist)
  and measurement scripts (after a run). Reasoning must run unchanged, and mean the same, under
  a feature extractor for a different world (one dimension, three dimensions, continuous values,
  sound).
- Authority is the paper, research/author-rulings.md, and my own words in a conversation.
  Nothing Claude wrote is authority: not a spec, a ledger, an "interpretation", a build
  contract, a code comment or a memory note. Never cite one as the reason for a mechanism or a
  constant.
- Where the paper is silent or says TODO, do not fill the gap in code. Stop and ask. Labels
  such as "unruled", "experiment only" or "flagged" are a status to report, never permission to
  build.
- Before building anything that touches the agent's reasoning, match each piece to the paper
  element and .tex line it implements, or to my verbatim statement with its date. That list is
  for the independent checker, not for me. A piece with neither is not built: it becomes one
  question to me, asked the way the section above says.
- A problem stated as a symptom in a test world ("it walks into a wall", "it always predicts
  stay") is first restated in the paper's graph terms, and the first question is whether the
  code producing it is the paper's. If it is not, the fix is removal, not repair. A test
  world's score is never the reason for a design.
- For every option offered to me for the agent's reasoning, say in a full sentence whether the
  paper already says it (with the .tex line) or what it would add to the paper. Never a label
  in place of the sentence: on 2026-12-23 I had to ask what "In the paper: no -- adds X" meant.
- If an instruction of mine would put knowledge of a world into reasoning, say so before doing
  it.
- Before reporting results of a build that touched reasoning, have an independent agent check
  the change against the paper for this class of defect. Its brief is the paper and the diff,
  not the goal of the change. Report its findings before any number.
- When I rule on something in a conversation, write it into emergent-concepts-wip.tex the
  same day (see "The working copy" above), so the ruling does not live only in Claude's notes.
- In every design or build reply, say in a full sentence what in it the paper does not already
  say, or that nothing is. Never a label: on 2026-12-23 I had to ask what "Outside the paper:
  only that" meant. check_reply.py refuses both labels.

## Iterating on feature extractors

Agreed 2026-12-24. The wording below is Claude's; my words were "add the rules". What I asked
for, verbatim: "I'd like you to iterate on fixing then measuring, but I don't want you to
fixate on perfection to the point of making incredibly complex extractors with lots of special
cases or extractors that are over-indexed on the specific examples."

- Three rounds of fix then measure, then report. I listen and decide whether more rounds are
  worth it.
- Each fix is one general rule, said in one sentence that names no sound and holds no number
  chosen from a test sound.
- Removing or merging rules is Claude's to do. Adding a Feature or a hand-set number (a
  tolerance, a threshold) needs my yes first: one question, with an example. Report the count
  of Features and of hand-set numbers every round.
- Keep a set of sounds that is never studied: only their total scores are read, and no fault
  is ever traced inside them. A fix is kept only if those sounds do not get worse. A sound that
  has had a fault traced in it leaves the set; add new recordings before reusing one.
- A fix that fails comes out whole. No exception is added to rescue a fix that made another
  sound worse.
- The sounds never studied, as of 2026-12-24 (research/egocentric-perception/
  feature-extraction-examples/): the real places cafe, living room, office and train station
  (snd/real-*.wav), and the two voices in speech/ other than the woman and the man used in
  the trials so far.
