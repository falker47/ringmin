# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1), from the clock of this machine.

## 2026-12-15 16:45 — Startup

- the time is approximate: the first command of the task was not timed
- repository HEAD: `27d1223` on `main`
- working-tree state: clean
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`,
  `research/NEXT_RESEARCH_STEPS.md` in full, the headings and the section
  “Journal manuscripts and replacement packages, 2026-12-01” of
  `knowledge/PUBLICATION_HISTORY.md`, the three templates and, as a model,
  the dossier of `TASK-20261215__paper_ii_sidma_submission`
- task mode: STRICT, since the roadmap is the sole ranked source of
  priorities and the section speaks of two journal submissions
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: a change outside the section; facts of the submissions
  copied from the ledger, which owns them; a priority set without the
  author

## 2026-12-15 16:58 — The author's choice

- three options for the first priority shown to the author, each as the
  full text of the section: what the journals send comes first, with no
  research task until the author opens one; open now the first scientific
  question of the next section, a request of a journal coming first; hold
  everything until a journal answers
- the author chose the first
- no file was written before the choice

## 2026-12-15 17:00 — The section

- lines 37 to 56 of `research/NEXT_RESEARCH_STEPS.md` replaced by the
  chosen text, 21 lines; the CRLF line endings of the working copy kept
- kept from the old section: the rule on reopening a proof, and the
  statement that the priority changes no scientific claim or accepted
  baseline
- compared with `27d1223`: the 36 lines before the section and
  everything from the next heading to the end of the file are identical
- the link of the section points to the heading “Journal manuscripts and
  replacement packages, 2026-12-01” of the ledger, which occurs once
- `CURRENT_STATUS.md` rewritten; this dossier written
- full test suite, first run, started at 17:02:02 on that text: exit 0.
  Superseded by the run of the last entry

## 2026-12-15 17:07 — Review of the diff before the commit

- four read-only reviews of what this task wrote (single ownership of
  each claim, simpler wording, links and numbers, depth of the claims)
- links, anchors, line ranges, the commit, the versions, the tags and the
  names of the journals: no failure
- three sentences of the section, as the author had seen it, reworded;
  the priority is the one chosen:
  - “the first priority is to answer what they send: a request from an
    editor or a referee report comes before any other task” said the rank
    twice and left out a decision of a journal: now “what they send comes
    before any other task: an editor's request, a referee report or a
    decision”
  - “No research task is open in the meantime. The questions below keep
    their order, and the first of them starts when the author opens it.”
    stated the current execution state, which belongs to
    `CURRENT_STATUS.md`: now a rule, “In the meantime no research task
    starts unless the author opens one. The questions below keep their
    order.”
  - “The submitted manuscripts, their packages and release tags and the
    public arXiv versions remain unchanged” read as a freeze for the
    whole review, against the priority itself, since the answer to a
    referee report can be a revision: now “This priority changes no
    submitted manuscript, package, release tag or public arXiv version”;
    the last sentence now says that a revision or an arXiv replacement
    “needs a decision of its own”
- the section is still 21 lines, and the comparison with `27d1223`
  outside it was run again: identical
- `CURRENT_STATUS.md`: the result no longer restates the priority and the
  chronology of the choice; “Not verified” now names arXiv, the remote
  tags and the header lines carried over; the next task has an outcome
  that can be decided and covers a decision of a journal
- [`TASK_STATUS.md`](TASK_STATUS.md): the handoff links the roadmap and no
  longer copies it; “wording” replaced where three different priorities
  were meant; one of the five statements that the rest of the roadmap is
  unchanged removed; two items reworded
- this log: “wordings” in the entry of 16:58 and the name of the heading
  in the startup entry corrected
- left as it is: the header lines of `CURRENT_STATUS.md`, carried over as
  in the earlier versions of that file

## 2026-12-15 17:09 — Final checks

- full test suite, started at 17:07:16 on the final text of the two
  tracked files: `149 passed, 6 skipped, 4 subtests passed in 66.48s`,
  exit 0; `verify.py --start 3 --stop 8 --skip-frontier`: exit 0, `n=03`
  to `n=08` pass
- [`EVIDENCE.md`](EVIDENCE.md) written, with the checks behind the gates
- `git status --short`, the complete diff, the three untracked files read
  in full and the whitespace checks: as in the last sections of the
  evidence
- state `READY_FOR_REVIEW`; commit and push wait for the author's word
  on the final text

## 2026-12-15 17:12 — The author's word

- the final text of the section, with the three reworded sentences, shown
  to the author together with the results of the checks
- the author accepted it and asked for the commit and the push
- this entry added after the final checks; the whitespace check of this
  file run again, no output
