# Task Status

```text
task=TASK-20261210__paper_i_arxiv_v5_submission
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-10
updated_at=2026-12-10
arxiv_submission=submit/8505486, replacement of 2607.28654, status "submitted"
scheduled_announcement=2026-12-11 01:00 UTC (arXiv receipt)
```

## Objective

Compare the PDF that arXiv compiles from `submission/arxiv_p1_v5/` and the
metadata of the replacement of arXiv:2607.28654 with the package, and
record the result.

## Scientific or engineering question

Engineering only. Does the PDF that arXiv builds from
`arxiv_p1_v5_source.tar.gz` render the same pages as
`submission/arxiv_p1_v5/main.pdf`, and are the submitted title, authors,
abstract, comments, MSC classes, license and category those of the
package? No mathematical claim is made or changed.

## In scope

- the replacement itself: at the author's request in this task, the
  upload was made in the author's browser from the author's account; each
  certification (contact data, Submittal Agreement) and the final Submit
  were made on the author's explicit instruction, Submit on condition that
  the compiled PDF match the package;
- the comparison of arXiv's preview PDF with the package PDF, of the
  submitted metadata with the package files, and of the arXiv receipt;
- a build of the tarball with TeX Live 2023 on Linux, as a second TeX
  distribution;
- this dossier, `submission/arxiv_p1_v5/COMMENTS.txt` and `SUBMIT_HERE.md`
  (the comments arXiv accepted), `submission/AUTHOR_ACTIONS_IT.md`,
  `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`.

## Out of scope

- the manuscript, its PDF, the tarball and `submission/SHA256SUMS`: read,
  not written; the tag `paper-i-jogo-r3` is not touched;
- the cross-list `math.OC`, which the author chose in this task: arXiv
  sends a cross-list request for 2607.28654 to the pending replacement,
  whose steps have no category field, so it can only be filed after the
  announcement;
- the public v5, which arXiv announces after this task;
- the JOGO submission;
- the loose ends of the earlier task named in its handoff.

## Expected delta

Six new files in this folder (three of them the scripts of the
comparison, under `checks/`); `COMMENTS.txt` shortened to the 353
characters arXiv accepted and the comments row of `SUBMIT_HERE.md`; step 3
and Section 3 of `AUTHOR_ACTIONS_IT.md`; the status and a new paragraph of
the 2026-12-01 section of `PUBLICATION_HISTORY.md`; `CURRENT_STATUS.md`
rewritten for this task. No file under `paper_assets/` and no built file
under `submission/` changes.

## Protected paths potentially affected

- `submission/arxiv_p1_v5/`: only `COMMENTS.txt` and `SUBMIT_HERE.md`
  change. Neither is listed in `submission/SHA256SUMS` or written by
  `build_packages.py`; `sha256sum -c` is run after the edits.
- `knowledge/PUBLICATION_HISTORY.md`: a public statement on a submission;
  each new statement is backed by a row of [`EVIDENCE.md`](EVIDENCE.md).

## Completion gates

- [x] tarball digest equal to its line of `SHA256SUMS` before the upload
- [x] arXiv compiled the tarball: pdfTeX 1.40.28, TeX Live 2025, 31 pages,
  no error
- [x] the 31 page content streams of the package PDF found byte-identical
  in arXiv's preview PDF, and all 39 embedded font programs
- [x] title, abstract, MSC classes equal to the package files (SHA-256
  prefix); comments equal to the shortened text the author chose
- [x] receipt read: metadata and the scheduled announcement
- [x] claims classified (engineering facts only)
- [x] durable memory updated (`PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`)
- [x] `git status --short` and the complete diff inspected, new files read
  in full, whitespace checks passed
- [x] no built or generated file changed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None.

## Handoff

The replacement of arXiv:2607.28654 is submitted (`submit/8505486`) and
scheduled for announcement on 2026-12-11 at 01:00 UTC. The PDF arXiv
compiled renders the package PDF page for page: every page content stream
and every embedded font program is byte-identical; it adds arXiv's stamp
on page 1 and ToUnicode maps with a few more entries. The metadata are the
package's, except the comments, cut from 459 to 353 characters by the
author's choice because arXiv accepts at most 400. Not covered: the public
v5 itself, the cross-list `math.OC`, Editorial Manager's compilation.

Next atomic task: once arXiv announces the replacement of 2607.28654
submitted on 2026-12-10, confirm that it is numbered v5 and that its PDF
and metadata are those recorded here, and record the public version in
`knowledge/PUBLICATION_HISTORY.md`.
