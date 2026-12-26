# The code that the recorded runs of the abstraction experiment started on, recovered

## What this branch is

The abstraction experiment was committed only once, after it was finished. This branch gives the code that its
204 recordings (4 of them are copies of another one) started on, from 2026-08-04 to 2026-08-07, as far as it
could be rebuilt; "How far to trust it" says what was tested. A recording is the output of one run; a run is
one execution of the program in a small test world, and a tick is one step of it. Times are UTC.

The branch has no parent in `main` or `workspace`. Each of its first 58 commits is the whole folder
`experiments/abstraction-experiment/` at the start of one or more runs, less what "What is not here" names.
One commit (fd55423bc4) is different: it is the folder at 2026-08-07 15:45:30, when a copy of src/ was made.
The 2 runs that used the copy started at 16:05 and 16:07. 33 different versions of src/ are among them; the
other commits differ only in documents and scripts. The author date is the moment of the first run that used
the state. The last commit only adds this folder:

    runs.tsv     204 lines, one for each recording: where it is kept, its commit, and how it was checked
    states.tsv   58 lines, one for each commit: number of runs, what is left out, results of a brief test

Both count recordings, so a copy counts too.

## How to get the code of a run

1. Find the run's folder name in runs.tsv and read `commit` and `needs`:

       git show origin/recovered/abstraction-experiment-code-at-run-starts:recovered-code/runs.tsv

2. Check the commit out beside your clone, for example:

       git worktree add ../run-code ca582d35c9

3. The program starts from the folder of the experiment, with Python 3.10 and numpy (1.26.4 was used here):

       cd ../run-code/experiments/abstraction-experiment/
       PYTHONHASHSEED=0 python3.10 -m src.harness --gym gridcreatures --ticks 100 --seed 1 --run-id try --runs-dir /tmp/try-runs

The settings of a recorded run are in its config.json, which is not published, so the repeat check below
cannot be redone from this branch alone. To compare the start of a run, give its full number of ticks and stop
it early: one of the test worlds depends on the total. 9 scripts name absolute paths of the machine they ran
on, which must be changed first.

## How the states were rebuilt

The recordings of the working sessions hold the files written, the text replacements, the files read and the
shell commands. On 2026-12-26 these steps were applied again in order, and the result was read off at the
start of each run. The start is the time at which the run wrote its config.json, after it had loaded its code.

## How far to trust it

- No saved copy of the whole folder in an intermediate state exists. The history rests on replaying the
  recorded changes. Replayed forward, they give the final content of all 103 Python files and of 35 of 41
  other files, which are documents, program output, data and shell scripts (5 files of program output are not
  replayed but taken from the disk, from the moment they were last written; 1 document was changed after the
  last run, in a way that is not recorded). All 1,773 recorded file reads of the two experiments (gym and
  abstraction) agree with it, and so do the size and time that 58 compiled Python files keep of their source.
- The repeat check: each run was started again on its rebuilt src/, by a small program that gave it the
  recorded settings and stopped it after 300 ticks, and the output was compared with the recording (2
  recordings are shorter; there all ticks were compared). 194 of the 204 recordings are identical in every
  byte of events.jsonl and truth.jsonl. The other 10 differ only in the last digits of some numbers. The
  likely cause is that the system libraries of the machine were replaced in September, after the runs. A
  second program, which starts the runs from their command line, gave the same results for all 204.
- An identical repeat does not prove a state. As a test, each run was also started from its command line on
  src/ as it was just before its last change. The output, or an error, tells the two apart for only 51 of 203
  recordings (the first recording has no earlier state). Of the other 152, 146 execute no changed code in
  those ticks, and 6 execute some with the same output. runs.tsv says it for each run.
- The rebuilt files were also compared with text that the shell printed at the time. No contradiction was
  found. For 171 of the 522 versions of files in src/ at least one printed piece agrees with the rebuilt file,
  often a small part of it or only its size. For the other 351 nothing was printed; 320 of them were replaced
  within a minute. 58 of the 204 recordings started with at least one such version.
- Nothing after tick 300 was tested. Documents and the analysis and report scripts are not tested by any
  repeat; they rest on the history alone.
- For 10 runs a file changed within seconds of the start, so the state of the whole folder may be off by that
  one file: an analysis or launch script (6 runs) and a document (1 run); one run counts twice here. For 4
  runs the file is in src/; it is a scoring or analysis module that a run never loads. For the files in src/,
  `note` gives the reason; for the others it only names the file, and the tree is the one at the start.
- 4 recordings (2 runs, each kept in two folders) ran on a copy of src/ made at least 19 minutes before they
  started. They are mapped to the tree at the moment of the copy.
- `confirmed_from_one_side_only` in states.tsv, and the same words in a commit message, name a file whose
  content follows from the recorded steps but was not confirmed by a later sight of the file (1 file in 1
  commit).
- A brief test of each of the 58 commits: the files compile on 58, all modules under src/ load on 58, and a
  run of 100 ticks gives the same output twice on 58. Some modules hold a self-test: over all states 797 pass,
  1 fail and 0 take over 60 seconds. states.tsv gives them for each state. The failure is original: in the
  recorded session the same two checks failed less than a minute before the run.

## Runs that need more than the tree

No run needs a file that is missing here: the launch scripts are in the tree.
- 1 run was started by a script that replaces a function of the program in memory; `needs` names the function
  and the script.
- 2 runs were started from inside another Python program that does not change the output; `note` names it.
- `note` also names the shell script that started 27 other runs.

## What is not here

- Everything under runs/ and tmp/ but .py and .sh files: the output of the runs with their config.json,
  reports, and some hand-written notes; also logs, caches, and the recordings of the working sessions.
- experiments/abstraction-experiment/audits/d5-k11-forensics-out.txt (program output; not known whether it
  existed at this moment, in 1 commit).
- 1 script written after the last run started, which branch `workspace` leaves out too: conf-guard-census.py.
- 65 small scripts under runs/ and tmp/ (launch scripts and probes) are in the commits, although `workspace`
  leaves those folders out.
