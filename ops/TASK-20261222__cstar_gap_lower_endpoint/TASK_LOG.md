# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1), from the clock of this machine.

## 2026-12-22 01:26 — Startup

- repository HEAD: `55a60a7`, checked out in a worktree on a branch of
  its own; `refs/heads/main` of the remote is the same commit
  (`git ls-remote`)
- working-tree state: clean
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`;
  the note `research/cstar_gap_certificate_2026-12/NOTE.md` in full; of
  `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md` the headings, the global-limit
  entry and the entries that name an endpoint of `C_*`;
  `research/NEXT_RESEARCH_STEPS.md` in full; Sections 1 to 3 of
  `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md`; the header, the
  result and Section 8 of `research/cstar_structure_2026-12/NOTE.md`;
  the head of `RINGMIN_REVIEW_PROTOCOL.md`; the three templates and, as
  the model for form, the dossier of
  `TASK-20261220__cstar_bracket_integration` and its commit `277de06`;
  the report of the review of 2026-12-22, which is not in the repository
- task mode: STRICT, since the task changes a classified mathematical
  claim in its owning ledger
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: a dependent bound written as an unconditional one; the
  review of 2026-12-22 read as the protocol review, or credited with
  more than its report says; the old endpoint dropped although it stays
  true; `C_1` or Proposition S entering the ledger by the side; the same
  claim in two ledgers; a certificate, a verifier or a log touched, which
  would break the hashes of the note

## 2026-12-22 01:26 — What is on main, and what the review record rests on

- `git reflog` of `origin/main`: `55a60a7`, “update by push”,
  2026-12-22 01:16 +0100, after `277de06`. `277de06` is an ancestor of
  `55a60a7`. `git diff --name-status 277de06 55a60a7`: 33 files, all
  added, none modified: 17 under `research/cstar_gap_certificate_2026-12/`
  and 16 under `research/cstar_structure_2026-12/`
- the two commits left `CURRENT_STATUS.md`, the ledgers and the roadmap
  as they were at `277de06`, and wrote no dossier: each note folds its
  dossier into itself
- the review of 2026-12-22 has no file in the repository. Its report was
  read in this task, outside the repository, together with the list of
  the files of its code; none of that code was run. What this task
  writes about the review is what the report says, and it is written as
  the report's word. The report is by a read-only session on `55a60a7`;
  it says that author and reviewer are sessions of the same model, and
  that it is not the review of `RINGMIN_REVIEW_PROTOCOL.md`
- whether the report and the code of the review should be tracked in the
  repository is the author's decision. It is not taken here: the ledger
  and the note say that they are not tracked
- hosted CI for `55a60a7`, read with `gh`: run `50922884418` for the push
  of the branch and run `50933382958` for the push to `main`, workflow
  `CI`, both `success`. The steps of the second were read: all
  succeeded. The workflow runs `python -m pytest` with
  `testpaths = ["tests"]` and the verifiers of the repository; it does
  not run the tests or the verifier of the new folder

## 2026-12-22 01:26 — Checks before any edit

- the verifier on `cert/gap_n1600.json` with `python -I -S`, at
  `55a60a7` with a clean tree: `PASS`, exit 0, 14 s, with the lines of
  the note
- hashes of the sixteen files that Section 11 of the note lists, computed
  on the files as stored by git: all equal to the note
- the distance between `pi_upper` of the verifier and `pi`, computed
  with code of this task (exact rationals, `pi` enclosed by another
  formula): `2.2550e-45`, and `pi_upper > pi`. It is the number of the
  review
- full test suite, from 01:27:00 to 01:28:55: `149 passed, 6 skipped,
  4 subtests passed in 108.22s`, exit 0
- `git status --short` after the runs: empty

## 2026-12-22 01:29 — The edits

- global ledger, entry “Second-neighbour and cyclic-word certificates:
  narrower endpoints (December 2026 notes)”. The heading is kept, with
  one sentence that says why: links and notes name it. In the table: one
  new row for the statements of the note (exact theorems,
  author-internal), one for the certified checks on `cert/gap_n1600.json`
  (computer-certified finite results); the row of the enclosure now has
  `0.140861865114` as its lower endpoint, as a proved corollary that
  depends on the global-limit theorem; one new row keeps
  `C_* >= 0.140859570128` as a true bound by a different method; the row
  of the numerical observations names the float linear program of the
  note
- “Consequences”: the width is `1.109e-6`; the old endpoint and the old
  width are dated; the sentence on the `liminf` form is restricted to the
  two bounds for which notes state it, and says that the new note states
  its bound for `C_*` only
- “Not implied”: the verifier of the note still names the old endpoint
  as the one of the ledger and is not edited; of the structure note only
  the statements that the new note proves again are recorded;
  Proposition S, its closed-form value and its model are not
- “Review status”: the existing text, unchanged, is now headed as the
  status of the two earlier notes; a second block records the review of
  2026-12-22
- the four passages of the ledger that point to the entry name no value
  of the endpoint and stay as they are. A search for `0.14085957` outside
  the December notes and the earlier dossier finds the old endpoint only
  in the entry itself
- the note: the lines `branch=` and `state=` of the header, a new line
  `status_updated=`, one dated paragraph after the header; status
  phrases in the list and in the table of Section 0, in Section 4.3 and
  in the second limit of Section 9; a block “Status on 2026-12-22” at
  the end of Section 9, one sentence at the head of Section 10, one line
  in Section 12.1, entry 13 of the log of Section 12.2, one paragraph at
  the end of Section 13
- the three corrections that the review asked for, in the note:
  Section 2.1, the limit theorem is referred to the sections of the
  limit note that prove it and not only to Section 1; Section 4.2,
  “within `1e-20`” becomes “`2.3e-45` above”; Section 9, the sentence on
  hosted CI says what ran after the push
- `CURRENT_STATUS.md` rewritten for this task; its header lines on tags,
  arXiv and journals are carried over; its next atomic task is unchanged
- roadmap: read, not changed. Its first priority is the journal review
  of the two manuscripts and says that no research task starts unless
  the author opens one; a larger lower endpoint changes neither. Its
  paragraph on the strongest explicit interval and its question on a
  primal/dual method are left for the author, as in the earlier dossier
- `PROJECT_KNOWLEDGE.md`: not changed; its module index already covers
  the global ledger, and no central guardrail changes
- `research/cstar_structure_2026-12/NOTE.md`: not changed. Its header
  still describes its branch; the handoff names it
- line endings: the working copies of the ledger, of the note and of
  `CURRENT_STATUS.md` have CRLF and keep it; the new files have LF.
  `core.autocrlf=true` stores all of them with LF

## 2026-12-22 01:33 — Verification on the edited tree

- the verifier on `cert/gap_n1600.json` with `python -I -S`: `PASS`,
  exit 0, from 01:33:28 to 01:33:47. The nine lines from `PASS` to the
  last one are identical to `logs/verify_n1600.log` as stored by git
- the same verifier on the certificate exactly as stored by git (the
  working copy carries one carriage return added by the checkout):
  `PASS`, exit 0, the same eight lines of numbers
- tests of the folder: `9 passed in 39.49s`, exit 0
- full test suite, started at 01:34:30: `149 passed, 6 skipped,
  4 subtests passed in 109.32s`, exit 0
- no test reads a file that this task edits: a search in `tests/`,
  `independent_check/`, `scripts/` and `.github/` finds the names of the
  edited files only in three comments that cite earlier dossiers
- link, path and whitespace checks, `git status --short` and the
  complete diff: as in the last sections of the evidence

## 2026-12-22 01:37 — Handoff

- final state: `READY_FOR_REVIEW`; nothing committed, nothing pushed
- files changed: `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`,
  `research/cstar_gap_certificate_2026-12/NOTE.md`, `CURRENT_STATUS.md`;
  new: the three files of this folder
- unresolved items: the list “Not covered, and left as it is” of
  [`TASK_STATUS.md`](TASK_STATUS.md); the author's decision on tracking
  the report and the code of the review
- commit and push to `main` wait for the author's explicit yes, given on
  the diff
- exactly one next atomic task: the one of `CURRENT_STATUS.md`

## 2026-12-22 08:18 — The author's word

- shown to the author at the end of the work of the night: the list of
  the files with what changed in each, the commands with their results,
  the classes, the residual limits, the items left as they are, and the
  open decision on tracking the report and the code of the review. Two
  answers were offered: commit and push to `main`, or track the review
  first
- the author chose commit and push to `main`. The report and the code of
  the review stay outside the repository, as the ledger and the note say
- `refs/heads/main` of the remote read again at 08:18: still `55a60a7`.
  The commit is made on the branch of this worktree, at `55a60a7`, and
  pushed to `main` as a fast-forward, without force
- before the commit the three files of this folder were read in full on
  disk. Corrected there: the heading of the handoff entry above read
  01:40, ahead of the clock, and now reads 01:37; the row of the link
  check in the evidence now has the count on all six files; the row of
  the second run of the suite now has its exit code
- no code is in the diff, only Markdown, so no cleanup pass on code was
  due
- this entry added after the final checks; link, path and whitespace
  checks of this folder and `git diff --check` run again, no finding
