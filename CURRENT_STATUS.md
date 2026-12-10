# Current status

```text
repository=falker47/ringmin
task=TASK-20261210__paper_i_arxiv_v5_submission
mode=STRICT
state=READY_FOR_REVIEW
integration=committed on main together with this file
release_tags=paper-ii-sidma-r4, paper-i-jogo-r3
arxiv_public=2607.28654v4, 2609.13630v5 (2607.28654 read through the arXiv API on 2026-12-10)
arxiv_submitted=replacement of 2607.28654 (submit/8505486), announcement scheduled 2026-12-11 01:00 UTC
observed_on=2026-12-10
```

## Current task and scope

The arXiv replacement of Paper I (2607.28654, v4 to v5) from
[`submission/arxiv_p1_v5/`](submission/arxiv_p1_v5/SUBMIT_HERE.md), and
the comparison of what arXiv compiled and recorded with the package. The
[dossier](ops/TASK-20261210__paper_i_arxiv_v5_submission/TASK_STATUS.md)
holds the scope, the
[log](ops/TASK-20261210__paper_i_arxiv_v5_submission/TASK_LOG.md) and the
[evidence](ops/TASK-20261210__paper_i_arxiv_v5_submission/EVIDENCE.md).

- **Submission:** made on 2026-12-10 from the author's account, at the
  author's request, with the tracked tarball alone; `submit/8505486`,
  status “submitted”.
- **PDF:** arXiv compiled 31 pages with TeX Live 2025. Every page content
  stream and every embedded font program of `main.pdf` is byte-identical
  in arXiv's preview PDF; arXiv adds its stamp and ToUnicode maps with a
  few more entries.
- **Metadata:** title, authors, abstract, MSC classes, license and the
  category `cs.CG` are the package's. The comments are shortened from 459
  to 353 characters (arXiv's limit is 400), by the author's choice;
  `COMMENTS.txt` now holds the submitted text.

## Verification gates and blockers

Done in this task, with evidence in the dossier: the tarball against
`submission/SHA256SUMS`; arXiv's compilation log; the stream comparison of
the preview PDF with the package PDF; the form fields against the package
files by digest; the arXiv receipt; a build of the tarball with TeX Live
2023, 31 pages and the same normalised text.

Not verified: the public v5 and its final stamp; the cross-list `math.OC`
that the author chose, which arXiv takes only after the announcement;
Editorial Manager's compilation; the hosted CI runs of `de34765`; Appendix
D by a human referee. The full test suite and the verifiers of Section 10
were last run by the revision 3 task. Commit and push do not imply
mathematical acceptance.

No blocker.

## Exactly one next atomic task

Once arXiv announces the replacement of 2607.28654 submitted on
2026-12-10, confirm that it is numbered v5 and that its PDF and metadata
are those recorded in the dossier, and record the public version in
`knowledge/PUBLICATION_HISTORY.md`.
