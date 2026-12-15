# Task Status

```text
task=TASK-20261215__paper_ii_sidma_submission
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-15
updated_at=2026-12-15
journal_submission=SIAM Journal on Discrete Mathematics, 2026-12-15, 15:53 local time (UTC+1), author's report
release_tag=paper-ii-sidma-r4 (7bbb774)
```

## Objective

Record the submission of Paper II to the SIAM Journal on Discrete
Mathematics on 2026-12-15, and commit it together with the record of
Paper I of the same day
([`TASK-20261215__paper_i_crosslist_jogo_submission`](../TASK-20261215__paper_i_crosslist_jogo_submission/TASK_STATUS.md)),
which another session was still writing, uncommitted, when this task
began.

## Scientific or engineering question

Engineering only. What does the repository know of the submission: who
reports it, which files the draft held and when they were read, and what
was not read? No mathematical claim is made or changed.

## In scope

- the author's report of the submission: date, time, tag of the
  manuscript;
- the files of the draft as this session read them in the author's
  account at 11:23 on 2026-12-15, before the submission;
- the tag `paper-ii-sidma-r4` on the remote and the tracked package;
- this dossier, `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`,
  `submission/AUTHOR_ACTIONS_IT.md`, one sentence of `README.md`;
- in the Paper I dossier and in what that task wrote in the four tracked
  files: the manuscript number taken out, and what the Paper II
  submission made out of date rewritten.

## Out of scope

- the journal's site after the submission: not read;
- the manuscript, the packages under `submission/`,
  `submission/SHA256SUMS`, the tags and the certificates: read, not
  written;
- `submission/p2_sidma/SUBMIT_HERE.md` and `COVER_LETTER.md`, part of the
  package: they still read as instructions for a submission to come;
- `research/NEXT_RESEARCH_STEPS.md`, whose first priority predates both
  submissions: left as the next task;
- the content of the Paper I record, apart from the two changes named in
  the last item of “In scope”.

## Expected delta

Three new files in this folder. `CURRENT_STATUS.md` rewritten for this
task. In `PUBLICATION_HISTORY.md`, in `AUTHOR_ACTIONS_IT.md`, in one
sentence of `README.md` and in the Paper I dossier, the changes that the
entries of 16:13 and 16:28 of the [log](TASK_LOG.md) list. No file under
`paper_assets/` or `results/` and no built file under `submission/`
changes.

## Protected paths potentially affected

- `knowledge/PUBLICATION_HISTORY.md`: a public statement on a journal
  submission; it says who reports it and what was read.
- `README.md`: the sentence on the journal manuscripts.
- `submission/`: only `AUTHOR_ACTIONS_IT.md` changes; `sha256sum -c
  SHA256SUMS` is run after the edit.
- the dossier of another task, not yet committed: changed only as the log
  lists, with an entry in its own log.

## Completion gates

- [x] the submission recorded as the author's report, with date and time
- [x] the files of the draft at 11:23: four equal by SHA-256 to
  `submission/SHA256SUMS`, two to the PDFs that arXiv served that morning
- [x] tag `paper-ii-sidma-r4` on the remote; `submission/p2_sidma/` and
  `paper_assets/journal_p2_sidma/` unchanged since it
- [x] no manuscript number of either journal in the tracked files or in
  the two dossiers
- [x] claims classified (engineering facts; the submission and the
  identity of the manuscript by the author's report)
- [x] durable memory updated (`PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`)
- [x] full test suite and smoke run of the verifier, local
- [x] `git status --short` and the complete diff inspected, new files read
  in full, whitespace checks passed
- [x] no built or generated file changed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None.

## Handoff

By the author's report, Paper II was submitted to the SIAM Journal on
Discrete Mathematics on 2026-12-15 at 15:53 local time (UTC+1), with the
manuscript of the tag `paper-ii-sidma-r4`. This task did not read the
journal's site after the submission. What the draft held at 11:23 the
same day is in the table of the [evidence](EVIDENCE.md).

Not covered: whether a file of the draft changed between 11:23 and the
submission; the status of the submission; the fields of the form; any
message of the journal.

The record of Paper I of the same day is committed with this task; its
evidence is in the dossier of that task.

Next atomic task: the one of `CURRENT_STATUS.md`, on the first priority
of `research/NEXT_RESEARCH_STEPS.md`.
