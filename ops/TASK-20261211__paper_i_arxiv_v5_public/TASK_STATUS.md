# Task Status

```text
task=TASK-20261211__paper_i_arxiv_v5_public
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-11
updated_at=2026-12-11
arxiv_public=2607.28654v5, dated 2026-12-10 09:02:01 UTC, in the cs.CG listing of 2026-12-11
cross_list=math.OC requested as submit/8513069, status "submitted"; not public yet
```

## Objective

Confirm that the replacement of arXiv:2607.28654 submitted on 2026-12-10
(`submit/8505486`) is public as v5 and that its PDF and metadata are those
recorded in
[`TASK-20261210__paper_i_arxiv_v5_submission`](../TASK-20261210__paper_i_arxiv_v5_submission/TASK_STATUS.md);
record the public version in `knowledge/PUBLICATION_HISTORY.md`; then
request the cross-list `math.OC`, as the author asked.

## Scientific or engineering question

Engineering only. Is the latest public version of 2607.28654 numbered v5;
are its title, authors, abstract, comments, MSC classes, category and
license those of `submission/arxiv_p1_v5/`; does its PDF show the pages of
`submission/arxiv_p1_v5/main.pdf`? No mathematical claim is made or
changed.

## In scope

- the public record read without a login: the arXiv API, the abstract
  pages of v1 to v5, the cs.CG listing of the day, the PDF of v5;
- two comparison scripts under [`checks/`](checks/);
- this dossier, `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`,
  `submission/AUTHOR_ACTIONS_IT.md`, `submission/arxiv_p1_v5/SUBMIT_HERE.md`;
- the cross-list request `math.OC` for 2607.28654 in the author's browser,
  on the author's instruction in this task.

## Out of scope

- the manuscript, its PDF, the tarball and `submission/SHA256SUMS`: read,
  not written;
- the earlier dossier, which stays as written; where this task found more
  than it recorded, the difference is stated here;
- the source and the HTML version that arXiv serves for v5: not fetched;
- the JOGO submission;
- `README.md`, which still names v2 as the paper record.

## Expected delta

Five new files in this folder (two of them scripts, under `checks/`). In
`PUBLICATION_HISTORY.md`, the status paragraph of the 2026-12-01 section
and its Paper I v5 paragraph. `CURRENT_STATUS.md` rewritten for this task.
Row 3, row 4, Section 3 and the category note of `AUTHOR_ACTIONS_IT.md`.
One paragraph and the cross-list row of `SUBMIT_HERE.md`. No file under
`paper_assets/` and no built file under `submission/` changes. A second
commit records the cross-list request in the same files.

## Protected paths potentially affected

- `submission/arxiv_p1_v5/`: only `SUBMIT_HERE.md` changes. It is not
  listed in `submission/SHA256SUMS`; `sha256sum -c` is run after the edit.
- `knowledge/PUBLICATION_HISTORY.md`: a public statement on a published
  version; each new statement is backed by a row of
  [`EVIDENCE.md`](EVIDENCE.md).

## Completion gates

- [x] latest public version is v5, by the arXiv API and the abstract page
- [x] title, author, abstract, comments, MSC classes, category, license
  equal to the package, field by field
- [x] public PDF: 31 pages; content streams, font dictionaries, font
  programs, figures and links of the package PDF on every page
- [x] differences from the package PDF listed in full (stamp, link, XMP,
  ToUnicode maps, document information)
- [x] comparison script checked on a PDF against itself and on two pairs
  that must fail
- [x] claims classified (engineering facts only)
- [x] durable memory updated (`PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`)
- [x] `git status --short` and the complete diff inspected, new files read
  in full, whitespace checks passed
- [x] no built or generated file changed
- [x] state set to `READY_FOR_REVIEW`
- [x] cross-list `math.OC` requested: `submit/8513069`, “submitted”

## Blockers

None. The first attempt at the cross-list stopped at arXiv's login page;
the author then logged in.

## Handoff

arXiv:2607.28654v5 is public, dated 2026-12-10 09:02:01 UTC and listed
among the cs.CG replacements of 2026-12-11. Its metadata are those of the
package. Its PDF has, on each of its 31 pages, the content streams, font
dictionaries, font programs, figures and links of the package PDF; arXiv
adds its stamp with a link on page 1 and XMP metadata, and changes 18 of
the 44 ToUnicode maps, so that the text extracted from the public PDF has
145 more characters (large operators, delimiters, radical signs) on 14
pages. The earlier dossier said the maps had “a few more entries”, from
the one map it read: true of 16; the two extension fonts gain 143 entries
each and 20 standard code points in place of private-use ones.

The cross-list `math.OC` was requested from the author's account after
the author's login: `submit/8513069`, “Cross list of 2607.28654”, status
“submitted”. The public record still has `cs.CG` alone.

Not covered: a pixel comparison of the rendered pages; the source and the
HTML version of v5; the announcement of the cross-list.

Next atomic task: once arXiv announces the cross-list `submit/8513069`,
confirm that `math.OC` is among the categories of 2607.28654 and record
it in `knowledge/PUBLICATION_HISTORY.md`.
