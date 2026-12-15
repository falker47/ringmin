# Evidence

## Environment

```text
repository_head=144bb6e (main, equal to refs/heads/main of the remote, read at 18:39)
working_tree=clean at startup
platform=Windows 11 (x86_64), Git Bash
python=3.14.3 (the interpreter's own executable), pytest 9.0.2
dependency_source=the environment installed on this machine; nothing installed in this task
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The first sentence of “Subsequent asymptotic scientific questions” drops its condition, and the last paragraph of “Closed directions to preserve” gives a rule for each manuscript | a decision of the author; no mathematical claim | the author's choice among three options for each sentence on 2026-12-15, in the [log](TASK_LOG.md) | no | |
| Both sentences entered the roadmap with `13ddb41`, when its first priority was the goal of 2026-09-11 | engineering fact | `git log -S` on each sentence; the roadmap at `13ddb41` | run again by one of the reviews | |
| The review packet of that goal exists since `3beb8d7`, and the single replacement candidate is superseded by two manuscripts, both recorded as submitted | engineering fact, owned by `knowledge/PUBLICATION_HISTORY.md` | `git log --diff-filter=A` on the packet; the three sections of the ledger that the [log](TASK_LOG.md) names | no | read in the ledger, not verified again; the packet records its own external acceptance as pending |
| Outside lines 61, 62, 85 and 86 the roadmap is identical to `144bb6e` | engineering fact | comparison of the lines after normalising the line endings; `git diff --numstat` | yes (a script and git) | |
| No manuscript number of a journal and no decision of a journal in the new lines or in the files of this task | engineering fact | a search for the shapes of such numbers and for words of a decision | no | finds only the strings searched |

## Commands and checks

Run in this task, locally. The script of the first row was written for
this task and is not kept in the repository.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| a script that compares every line of the working copy of the roadmap with `git show 144bb6e:research/NEXT_RESEARCH_STEPS.md`, run again at 18:37 after the review | 93 lines at `144bb6e` and now; lines 61 and 62 replaced by two, lines 85 and 86 by two, nothing else; 93 CRLF line endings, none bare | nothing changes outside the two sentences | the text of the two sentences |
| `git diff --numstat` | `4 4 research/NEXT_RESEARCH_STEPS.md`; `20 20 CURRENT_STATUS.md` | the size of the change | |
| `git log -S` on the first words of each old sentence, on the roadmap | `13ddb41` of 2026-09-11 for both, and no other commit | when the two sentences were written | |
| `git log --diff-filter=A` on `ops/GOAL-20260911__conclude_study/FINAL_REVIEW_PACKET.md` | `3beb8d7` of 2026-09-11 | the packet exists since that day | its review or its acceptance |
| search for `JOGO-`, `M` and six digits, `#` and three or more digits, three or more capitals with `-D-` and two digits, and for the words reject, decline, desk and withdraw, in the new lines of the roadmap, in `CURRENT_STATUS.md`, in `TASK_STATUS.md` and in `TASK_LOG.md` | no match | no manuscript number and no decision of a journal is written | strings of another shape; this file, which lists the strings |
| `python -m pytest -p no:cacheprovider -rs` with `PYTHONPATH=src`, full suite, started at 18:37:54 on the final text of the two tracked files | exit 0; `149 passed, 6 skipped, 4 subtests passed in 62.72s`. Skipped: five tests that need `pdflatex`, one whose external inputs are not on this machine | the code and the artifacts of the tree; a search in `tests/` finds no test that names the two edited files or this folder | nothing about the roadmap; not a hosted run |
| `python verify.py --start 3 --stop 8 --skip-frontier`, started at 18:38:59 | exit 0; `n=03` to `n=08`, each `incumbent=PASS local=PASS frontier=SKIP` | smoke run of the standalone verifier | not the frontier verification |
| `git ls-remote origin refs/heads/main` | `144bb6e` | the task starts from the commit of the remote | |
| arXiv, the remote tags, the journals' sites, the hosted CI runs of `144bb6e` | not read | | |

## Artifact and provenance checks

Not applicable: no artifact is read or written.

## Failed checks and negative evidence

- the entry of 18:29 of the [log](TASK_LOG.md) first said that the
  roadmap has 94 lines: the script counted the empty string after the
  last newline. Two of the reviews found it. The roadmap has 93 lines;
  the script was corrected and run again at 18:37, with the result of
  the table
- the review found in `CURRENT_STATUS.md` a statement on the packet
  stronger than what was read, and in the handoff of
  [`TASK_STATUS.md`](TASK_STATUS.md) two items without their place; the
  entry of 18:36 of the log lists what was changed
- the review had no finding on the four lines of the roadmap

## Final diff inspection

Made at 18:40, after the last edit of the two tracked files and of this
folder, this section aside.

- `git status --short`: `CURRENT_STATUS.md` and
  `research/NEXT_RESEARCH_STEPS.md` modified; this folder untracked;
  nothing else
- complete `git diff` inspected: yes, the two tracked files
- untracked additions inspected directly: yes, the three files of this
  folder, read in full
- direct whitespace check for untracked additions:
  `git diff --no-index --check /dev/null <file>` on each of the three, no
  output
- `git diff --check`: no output
- protected paths unexpectedly changed: none
- generated files unexpectedly changed: none

## Residual uncertainty

The texts of the two sentences are the author's decision. What the old
sentences referred to is read in the history of the roadmap and in the
publication ledger; nothing of either journal, of arXiv or of the remote
tags was read. The lines of the roadmap that this task leaves were
compared with `144bb6e`, not with the ledgers. The tests are local; the
hosted CI runs of `144bb6e` were not read.
