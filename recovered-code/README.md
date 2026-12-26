# The code that the recorded runs of the gym experiment started on, recovered

## What this branch is

The gym experiment was committed only once, after it was finished. This branch gives the code that its 222
recordings started on, from 2026-07-31 to 2026-08-03, as far as it could be rebuilt; "How far to trust it"
says what was tested. A recording is the output of one run; a run is one execution of the program in a small
test world, and a tick is one step of it. Times are UTC.

The branch has no parent in `main` or `workspace`. Each of its first 73 commits is the whole folder
`experiments/gym-experiment/` at the start of one or more runs, less what "What is not here" names. 38
different versions of src/ are among them; the other commits differ only in documents and scripts. The author
date is the moment of the first run that used the state. The last commit only adds this folder:

    runs.tsv     222 lines, one for each recording: where it is kept, its commit, and how it was checked
    states.tsv   73 lines, one for each commit: number of runs, what is left out, results of a brief test

When it ran, the experiment was in the folder `tmp/gym-experiment`, and some scripts name that path. The files
are here where branch `workspace` has them, under `experiments/gym-experiment`.

## How to get the code of a run

1. Find the run's folder name in runs.tsv and read `commit` and `needs`:

       git show origin/recovered/gym-experiment-code-at-run-starts:recovered-code/runs.tsv

2. Check the commit out beside your clone, for example:

       git worktree add ../run-code 52250d9243

3. The program starts from the folder of the experiment, with Python 3.10 and numpy (1.26.4 was used here):

       cd ../run-code/experiments/gym-experiment/
       PYTHONHASHSEED=0 python3.10 -m src.harness --gym gridcreatures --ticks 100 --seed 1 --run-id try --runs-dir /tmp/try-runs

The settings of a recorded run are in its config.json, which is not published, so the repeat check below
cannot be redone from this branch alone. To compare the start of a run, give its full number of ticks and stop
it early: one of the test worlds depends on the total. 13 scripts name absolute paths of the machine they ran
on, which must be changed first.

## How the states were rebuilt

The recordings of the working sessions hold the files written, the text replacements, the files read and the
shell commands. On 2026-12-26 these steps were applied again in order, and the result was read off at the
start of each run. The start is the time at which the run wrote its config.json, after it had loaded its code.

## How far to trust it

- No saved copy of the whole folder in an intermediate state exists. The history rests on replaying the
  recorded changes. Replayed forward, they give the final content of all 124 Python files and of all 54 other
  files (43 documents and 11 shell scripts). All 1,773 recorded file reads of the two experiments (gym and
  abstraction) agree with it, and so do the size and time that 58 compiled Python files keep of their source.
- The repeat check: each run was started again on its rebuilt src/, by a small program that gave it the
  recorded settings and stopped it after 300 ticks, and the output was compared with the recording. 202 of the
  222 recordings are identical in every byte of events.jsonl and truth.jsonl. The other 20 differ only in the
  last digits of some numbers. For 14 of the 20 the hash seed is known, and the likely cause is that the
  system libraries of the machine were replaced in September, after the runs. For the other 6 the hash seed is
  not recorded, and a different seed is as likely a cause: with the seeds 0 to 23, one of them
  (`objectworld-s2-t20000-20260731-162643`) is identical with seed 16, and the others with none. In all, 14
  recordings have no recorded hash seed: 12 were made before the program fixed it, and 2 were started by a
  script that set it too late. The repeat used 0 for them. A second program, which starts the runs from their
  command line, gave the same results for all 222.
- An identical repeat does not prove a state. As a test, each run was also started from its command line on
  src/ as it was just before its last change. The output, or an error, tells the two apart for only 65 of 222
  recordings. For 15 more, only the settings written to config.json do. Of the other 142, 86 execute no
  changed code in those ticks, and 56 execute some with the same output. runs.tsv says it for each run.
- The rebuilt files were also compared with text that the shell printed at the time. No contradiction was
  found. For 130 of the 429 versions of files in src/ at least one printed piece agrees with the rebuilt file,
  often a small part of it or only its size. For the other 299 nothing was printed; 267 of them were replaced
  within a minute. 42 of the 222 recordings started with at least one such version.
- Nothing after tick 300 was tested. Documents and the analysis and report scripts are not tested by any
  repeat; they rest on the history alone.
- For 8 runs a file changed within seconds of the start, so the state of the whole folder may be off by that
  one file: a document (2 runs) and an analysis or launch script (3 runs). For 3 runs the file is in src/, and
  a run can load it; the order was settled from the times of the run before (2 runs) or from the recorded
  trace (1 run). For the files in src/, `note` gives the reason; for the others it only names the file, and
  the tree is the one at the start.
- `confirmed_from_one_side_only` in states.tsv, and the same words in a commit message, name a file whose
  content follows from the recorded steps but was not confirmed by a later sight of the file (1 file in 1
  commit).
- A brief test of each of the 73 commits: the files compile on 73, all modules under src/ load on 73, and a
  run of 100 ticks gives the same output twice on 73. Some modules hold a self-test: over all states 345 pass,
  0 fail and 0 take over 60 seconds. states.tsv gives them for each state.

## Runs that need more than the tree

No run needs a file that is missing here: the launch scripts are in the tree.
- 4 runs were started with another hash seed than 0; `needs` gives it.
- For 14 runs (12 early ones and 2 of 2026-08-02) the hash seed is not recorded. 8 of them repeat exactly with
  seed 0; for the others an exact repeat may need the original seed. `hash_seed` marks them.
- 16 runs were started from inside another Python program that does not change the output; `note` names it.
- `note` also names the shell script that started 53 other runs.

## What is not here

- Everything under runs/ but .py and .sh files: the output of the runs with their config.json, reports, and
  some hand-written notes; also logs, caches, and the recordings of the working sessions.
