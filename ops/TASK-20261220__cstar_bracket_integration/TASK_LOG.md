# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1), from the clock of this machine.

## 2026-12-20 11:37 — Startup

- repository HEAD: `190436f`, checked out in a worktree on the branch
  `research/cstar-bracket-2026-12`; `refs/heads/main` of the remote is the
  same commit (`git ls-remote`), and so is `origin/main` after
  `git fetch origin main`
- working-tree state: clean
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`,
  both notes in full, `research/NEXT_RESEARCH_STEPS.md` in full, the head
  of `RINGMIN_REVIEW_PROTOCOL.md`, the three templates and, as a model,
  the dossier of `TASK-20261215__roadmap_two_presubmission_sentences`; of
  `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md` the headings and the entries
  that name an endpoint of `C_*` or of `C_2`
- task mode: STRICT, since the task classifies mathematical claims in
  their owning ledger
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: a conditional or dependent bound written as an
  unconditional one; the review of 2026-12-20 read as the protocol
  review, or credited with more than the author reports; the same claim
  in two ledgers; a certificate or a verifier touched by a run

## 2026-12-20 11:40 — What is on main, and what the review record rests on

- `git reflog` of `origin/main` in this worktree: `190436f`, “update by
  push”, 2026-12-20 10:50 +0100, after `4e02eb5`. `7803f90` is an
  ancestor of `origin/main`. `git diff --name-status 4e02eb5 190436f`:
  61 files, all added, none modified
- the two commits left `CURRENT_STATUS.md`, the ledgers and the roadmap
  as they were at `4e02eb5`, and wrote no dossier: each note says that it
  folds the dossier into itself
- the adversarial review of 2026-12-20 has no file in the repository: no
  branch of the remote and no path of the tree holds its report or its
  code. What this task writes about it is the author's report: the six
  statements reviewed, no gap and no counterexample, (D) and (C)
  re-proved with independent code, the four things it does not cover,
  and that it is not the protocol review. The author's record of that
  session adds that it was a separate read-only session on `190436f`,
  that (D) was re-proved for the three lower certificates and (C) for the
  six upper ones, and that for the two certificates with `204800` labels
  (C) was re-proved on the arcs shorter than 1, not on all pairs. All of
  it is written with the words “by the author's report”
- the symbol `C_2` has two meanings in the global ledger: the
  second-block coefficient of the reflected-block entries, about
  `0.1419`, and the constant of the radii `i^2` in the Paper II entry.
  The new entry says which one it means

## 2026-12-20 11:41 — Verifiers and tests before any edit

- the three verifiers on the nine certificates, with `python -I -S -B`,
  at `190436f` with a clean tree: nine `PASS`, exit 0 each, with the
  counts and the numbers of the notes; the three runs that have a
  recorded log print the same lines as the log
- hashes of the nine certificates and of the two verifiers that the
  later note lists, computed on the files as stored by git: equal to the
  notes
- full test suite, started at 11:43:10: `149 passed, 6 skipped in
  147.18s`, exit 0
- `git status --short` after the runs: empty

## 2026-12-20 11:46 — The edits

- global ledger: one new entry after the Paper II entry, “Second-neighbour
  and cyclic-word certificates: narrower endpoints (December 2026
  notes)”. Classes: the six statements are exact theorems,
  author-internal; (D) and (C) are computer-certified finite results;
  the enclosure of `C_*` is a proved corollary that depends on the
  global-limit theorem; the enclosure of `C_2` is a conditional claim;
  the finite-size law, the estimates and the float values are numerical
  observations
- four existing passages of the ledger each get one sentence that points
  to the new entry: the entry “General reflected-block transfer and the
  fourth-block global upper bound”, the “Consequences” of the Paper II
  entry, the subsection “Asymptotics”, and item 3 of “Primary open
  problems”. No sentence of theirs is removed or reworded
- the pointers first said “computer-certified and of a different class”.
  That read as the class of the endpoints, which is “proved corollary”
  and “conditional claim”. They now say that the new entry owns and
  classifies the endpoints
- both notes: the line `state=` of the header, a new line
  `status_updated=`, one dated paragraph after the header, and a block
  “Status on 2026-12-20” at the end of Section 8. The lists of Section 8
  are kept as written and are dated by one sentence. In the later note
  the phrase “not independently reviewed” in the table of Section 0 is
  replaced by a reference to the review of 2026-12-20: left as it was,
  it would contradict the header
- `CURRENT_STATUS.md` rewritten for this task; its header lines on tags,
  arXiv and journals are carried over
- roadmap: read, not changed. Its first priority is the journal review
  of the two manuscripts and says that no research task starts unless
  the author opens one; the integration of a result changes neither. Its
  paragraph on the strongest explicit interval and its question on a
  primal/dual method are left for the author
- `PROJECT_KNOWLEDGE.md`: not changed; its module index already covers
  the global ledger, and no central guardrail changes
- line endings: the working copies of the ledger, of the first note and
  of `CURRENT_STATUS.md` have CRLF and keep it; the later note and the
  new files have LF. `core.autocrlf=true` stores all of them with LF

## 2026-12-20 12:00 — Independent read of the diff before the commit

- one read-only review of the uncommitted diff by a separate agent, given
  the task as the author stated it, the two notes and `AGENTS.md`, and
  not the conclusions of this task. It ran from 11:49 to 12:00
- no wrong number, hash, path, count or anchor; nothing changed outside
  the intended files; the classes match the notes; no claim in a second
  ledger; leaving the roadmap unchanged judged defensible
- one sentence left in the ledger had become false: “The strongest
  current lower endpoint is supplied by the four-level common-chain
  entry” in the subsection “Asymptotics”. The sentence is kept; the
  pointer after it now says that since 2026-12-20 it holds among the
  explicit endpoints only. The pointers in the reflected-block entry and
  in the Paper II entry are dated in the same way
- the record of the review of 2026-12-20 said more than its source in
  two ways. The two table cells of the ledger on (D) and (C) had no “by
  the author's report”, and the cell on (C) did not say that the two
  words of `204800` labels were examined on the arcs shorter than 1
  only: both added. The lists of what the review does not cover read as
  complete: the ledger and both notes now say that the report names no
  independent check of the step from (D) and (C) to the decimal
  endpoints, which rests on the verifiers
- “no review under that protocol has accepted these results” and “has
  read the commits after `4e02eb5`” cannot be checked in the repository,
  and the registry of the protocol is out of scope: now “is recorded in
  this repository; its registry was not read”
- the row of `C_2` named `liminf b_n^(2)/n` where the endpoints bound
  `(1/pi) liminf b_n^(2)/n`: corrected. The later note has the same
  wording in the table of its Section 0, outside what this task edits
- two pointers called the endpoints “numerical”, a word that
  `AGENTS.md` uses for a class of observations: now “decimal”
- the last row of the table omitted Sections 3 and 5 of the later note
  and the word “heuristic” for the estimates: added
- the first note said that only its lower endpoint is superseded; its
  upper endpoint is too: both now named
- the review found the three placeholders that
  [`EVIDENCE.md`](EVIDENCE.md) still held while it read; they are filled
  in the next entry

## 2026-12-20 12:02 — Final checks

- full test suite on the edited tree, started at 11:49:46: `149 passed,
  6 skipped in 99.95s`, exit 0. The corrections of the entry above came
  after it and touch only the four documents and this folder, which no
  test reads
- link check, whitespace checks, `git status --short` and the complete
  diff: as in the last sections of the evidence
- certificates and verifiers: no path of the two folders is modified
  except the two `NOTE.md`
- state `READY_FOR_REVIEW`; commit and push wait for the author's word

## 2026-12-20 12:15 — The author's word

- the list of the files, the two enclosures with their classes, the
  record of the review and the results of the checks shown to the author
  at 12:02, with three options: commit and push to `main`, a local commit
  only, or nothing
- the author chose commit and push to `main`
- `refs/heads/main` of the remote read again at 12:15: still `190436f`.
  The commit is made on a new local branch at `190436f`, since `main` is
  checked out in another worktree, and pushed to `main` as a fast-forward;
  the branch `research/cstar-bracket-2026-12` stays at `190436f`
- this entry added after the final checks; the whitespace check of this
  file run again, no finding
