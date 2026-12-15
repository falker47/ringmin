# Task Status

```text
task=TASK-20261215__paper_i_crosslist_jogo_submission
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-15
updated_at=2026-12-15
arxiv_public=2607.28654v5, primary cs.CG, cross-list math.OC
journal_submission=Journal of Global Optimization, 2026-12-15, "New Submission"
```

## Objective

Record the publication state of Paper I on 2026-12-15: the cross-list
`math.OC` of arXiv:2607.28654, which the task of 2026-12-11 left as
requested, and the submission to the Journal of Global Optimization.

## Scientific or engineering question

Engineering only. Does the public record of 2607.28654 give `cs.CG` as
the primary category and `math.OC` as a cross-list, with v5 still the
latest version? Did Editorial Manager take the manuscript and assign it
a number? Which items does the submission hold, and does the PDF it built
show the pages of `submission/p1_jogo/main.pdf`? No mathematical claim is
made or changed.

## In scope

- the public record read without a login: the arXiv API, the abstract
  pages and the math.OC listing;
- the journal's Editorial Manager site in the author's session: the draft,
  its list of items, the two PDFs built from it, the approval of the
  submission at the author's instruction, the list of submissions being
  processed;
- one script under [`checks/`](checks/), and the metadata comparison of
  [`TASK-20261211__paper_i_arxiv_v5_public`](../TASK-20261211__paper_i_arxiv_v5_public/checks/compare_public_metadata.py),
  run as it is;
- this dossier, `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`,
  `submission/AUTHOR_ACTIONS_IT.md`, one sentence of `README.md`.

## Out of scope

- the manuscript, the packages under `submission/`,
  `submission/SHA256SUMS`, the tags and the certificates: read, not
  written;
- `submission/p1_jogo/SUBMIT_HERE.md`, part of the package: it still lists
  `main.pdf` among the files to upload;
- the fields of the Editorial Manager form, filled before this task;
- the Paper II submission to SIDMA.

## Expected delta

Four new files in this folder (one of them a script, under `checks/`). In
`PUBLICATION_HISTORY.md`, the status paragraph of the 2026-12-01 section,
one clause of its Paper I v5 paragraph and two new paragraphs.
`CURRENT_STATUS.md` rewritten for this task. In `AUTHOR_ACTIONS_IT.md`:
row 4, one sentence each in Sections 0 and 2, Sections 3 and 4, two
optional items and the first two lines of the last section. One sentence
of `README.md`. No file under
`paper_assets/` or `results/` and no built file under `submission/`
changes.

## Protected paths potentially affected

- `knowledge/PUBLICATION_HISTORY.md`: public statements on a published
  version and on a journal submission; each new statement is backed by a
  row of [`EVIDENCE.md`](EVIDENCE.md).
- `README.md`: the sentence on the journal manuscripts said that neither
  was submitted.
- `submission/`: only `AUTHOR_ACTIONS_IT.md` changes; `sha256sum -c
  SHA256SUMS` is run after the edit.

## Completion gates

- [x] primary category `cs.CG` and cross-list `math.OC`, by the arXiv API,
  the abstract page and the math.OC listing
- [x] v5 still the latest version, with the metadata of the package
- [x] PDF built by Editorial Manager: the 31 pages of the package PDF by
  lines of text, page size and number of figures, and no page with a
  failure notice
- [x] the script checked on an identical pair and on pairs that must fail
- [x] a manuscript number assigned (read, not recorded in this
  repository), date and status read in the author's account
- [x] claims classified (engineering facts only)
- [x] durable memory updated (`PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`)
- [x] `git status --short` and the complete diff inspected, new files read
  in full, whitespace checks passed
- [x] no built or generated file changed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None.

## Handoff

arXiv:2607.28654 lists `cs.CG` as its primary category and `math.OC` as a
cross-list; the math.OC listing of Monday 14 December 2026 has it as a
cross-list from `cs.CG`. v5, dated 2026-12-10 09:02:01 UTC, is still the
latest version.

Paper I is submitted to the Journal of Global Optimization: initial date
submitted 15 Dec 2026, status “New Submission”. The manuscript number is
not recorded in this repository. The items are `main.tex`, the six
figures, `sn-jnl.cls`, `sn-mathphys-num.bst`, `references.bib` and a link
to the tag `paper-i-jogo-r3`. The PDF built by Editorial Manager has 33
pages; its pages 2 to 32 have the lines of text, the page size and the
number of figures of the 31 pages of `submission/p1_jogo/main.pdf`. The
author-compiled `main.pdf` was removed from the items before the
approval, because Editorial Manager could not process it.

Not covered: the uploaded files byte by byte; the rendered pages; the
fields of the form that the cover page does not print; any message of the
journal after the submission.

Next atomic task when this dossier was written: the record of the
submission of Paper II to the SIAM Journal on Discrete Mathematics.
[`TASK-20261215__paper_ii_sidma_submission`](../TASK-20261215__paper_ii_sidma_submission/TASK_STATUS.md)
adds that record in the same commit, and the one next task is now in
`CURRENT_STATUS.md`.
