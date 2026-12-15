# Evidence

## Environment

```text
repository_head=27d1223 (main, equal to refs/heads/main of the remote, read at 17:08)
working_tree=clean at startup
platform=Windows 11 (x86_64), Git Bash
python=3.14.3 (the interpreter's own executable), pytest 9.0.2
dependency_source=the environment installed on this machine; nothing installed in this task
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The roadmap ranks first what the two journals send | a decision of the author; no mathematical claim | the author's choice among three options on 2026-12-15, in the [log](TASK_LOG.md) | no | the review reworded three sentences after the choice; the final text goes to the author before the commit |
| Both manuscripts were submitted on 2026-12-15, Paper II by the author's report | engineering fact, owned by `knowledge/PUBLICATION_HISTORY.md` | the status paragraph of the section that the roadmap links | no | read in the ledger, not verified again |
| Outside the section “Priority 1” the roadmap is identical to `27d1223` | engineering fact | comparison of the lines after normalising the line endings; `git diff` has one hunk | yes (a script and git) | |
| The one link of the new section resolves | engineering fact | the anchor computed from the headings of the ledger, where it occurs once | no | the rule for anchors is written by hand (lower case, punctuation dropped, spaces to hyphens); the page was not opened on GitHub |
| No manuscript number of a journal in the new section or in the files of this task | engineering fact | a search for the shapes of such numbers | no | finds only strings of the shapes searched |

## Commands and checks

Run in this task, locally. The scripts of the first, third and fourth row
were written for this task and are not kept in the repository.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| a script that replaces the lines from `## Priority 1 - ` to the next heading and compares the result with `git show 27d1223:research/NEXT_RESEARCH_STEPS.md`, run again at 17:07 on the final text | section at `27d1223`: lines 37 to 56; new section: lines 37 to 57, 21 lines; the 36 lines before identical; from the next heading to the end identical; CRLF kept | nothing changes outside the section | the text of the section |
| `git diff --numstat` | `21 20 research/NEXT_RESEARCH_STEPS.md`, one hunk `@@ -34,26 +34,27 @@`; `27 41 CURRENT_STATUS.md` | the size of the change | |
| the anchor of the link of the section against the headings of `knowledge/PUBLICATION_HISTORY.md` | `journal-manuscripts-and-replacement-packages-2026-12-01`: a heading of the ledger, one occurrence | the link has a target | the rendering on GitHub |
| search for `JOGO-`, `M` and six digits, `#` and three or more digits, in the new section, in `CURRENT_STATUS.md` and in the three files of this folder | no match | no manuscript number of a journal is written | strings of another shape |
| `python -m pytest -p no:cacheprovider -rs` with `PYTHONPATH=src`, full suite, started at 17:07:16 on the final text of the two tracked files | exit 0; `149 passed, 6 skipped, 4 subtests passed in 66.48s`. Skipped: five tests that need `pdflatex`, one whose external inputs are not on this machine | the code and the artifacts of the tree; no test reads the two edited files or the dossier | nothing about the roadmap; not a hosted run |
| `python verify.py --start 3 --stop 8 --skip-frontier`, after the test suite | exit 0; `n=03` to `n=08`, each `incumbent=PASS local=PASS frontier=SKIP` | smoke run of the standalone verifier | not the frontier verification |
| `git ls-remote origin refs/heads/main` | `27d1223` | the task starts from the commit of the remote | |
| arXiv, the remote tags, the journals' sites, the hosted CI runs of `27d1223` | not read | | |

## Artifact and provenance checks

Not applicable: no artifact is read or written.

## Failed checks and negative evidence

- a first run of the test suite, started at 17:02:02 before the review:
  exit 0, superseded by the run of the table
- the review of the diff found three sentences of the section to reword
  after the author's choice, a next task without an outcome that can be
  decided, and ticked gates without this file behind them; the entry of
  17:07 of the [log](TASK_LOG.md) lists what was changed

## Final diff inspection

Made at 17:09, after the last edit of the two tracked files and of this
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

The two submissions are as the ledger records them; nothing of either
journal, of arXiv or of the remote tags was read. The priority is the
author's decision, and the three sentences that the review reworded are
accepted only when the author accepts the final text. The tests are
local; the hosted CI runs of `27d1223` were not read.
