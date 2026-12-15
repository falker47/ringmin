# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1). Those given to the second are the modification
times of the downloaded files or the creation dates written in them; the
others are approximate.

## 2026-12-15 15:22 — Startup

- repository HEAD: `909635d`, equal to `origin/main`; working tree clean
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`,
  `knowledge/PUBLICATION_HISTORY.md`, `submission/AUTHOR_ACTIONS_IT.md`,
  `submission/p1_jogo/SUBMIT_HERE.md`, the dossier of
  `TASK-20261215__paper_ii_arxiv_v5_public`, the metadata script of
  `TASK-20261211__paper_i_arxiv_v5_public`
- task mode: STRICT
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: the pages of Editorial Manager are behind the author's
  login and cannot be read again by a reviewer

## 2026-12-15 15:29 — The public record

- fetched at 15:29:22: `/abs/2607.28654`, `/abs/2607.28654v5` and the API
  answer; later `/abs/2607.28654v6` (404) and, at 15:48:50, the math.OC
  page of recent listings
- categories `cs.CG` and `math.OC` on the API, with `cs.CG` primary;
  subjects “Computational Geometry (cs.CG); Optimization and Control
  (math.OC)” on both abstract pages
- metadata comparison of the task of 2026-12-11, unchanged:
  `RESULT: ALL EQUAL`
- the record is the last entry under “Mon, 14 Dec 2026” of the math.OC
  listing, marked “(cross-list from cs.CG)”

## 2026-12-15 15:30 — The draft in Editorial Manager

- the author's list “Submissions Waiting for Approval by Author” had one
  draft, with the title of the manuscript, begun on 15 Dec 2026, status
  “Needs Approval”
- the PDF built from it, downloaded at 12:44:53 when the draft was
  prepared (34 pages, created at 12:43:29), compared with
  `submission/p1_jogo/main.pdf`: pages 2 to 32 are the 31 pages of the
  manuscript; page 33 says that `main.pdf`, uploaded as “attachment to
  manuscript”, “cannot be opened and processed”, with no reason given;
  page 34 is the link to the supporting data
- first version of the comparison assumed that every page of Editorial
  Manager came before the manuscript and reported 0 of 31 equal pages; it
  also stopped once on a `UnicodeEncodeError` of the console. The script
  now looks for the page that carries page 1 of the package PDF and is
  run with `-X utf8`
- the author, shown this, chose to remove `main.pdf`, build the PDF again
  and approve the submission

## 2026-12-15 15:40 — Removal of `main.pdf`, second build

- “Edit Submission”, step “Attach Files”: 12 items; `main.pdf` (621.8 KB,
  “attachment to manuscript”) ticked alone and removed; 11 items left.
  No other step was changed
- the sizes that the step lists for the ten files left equal, to 0.1 KB,
  those of the files of `submission/p1_jogo/latex_source.zip`
- “Build PDF for Approval”; status “Building PDF”, then “Needs Approval”
- the new PDF (33 pages, created at 15:44:34), downloaded at 15:45:45 with
  “View Submission”: `RESULT: PASS`, 31 of 31 pages equal, no failure
  notice; page 33 is the link to the supporting data

## 2026-12-15 15:47 — Approval

- “Approve Submission”, confirmed in the dialog “Are you sure you want to
  approve this submission?”, at the author's instruction
- answer of Editorial Manager: “Thank you for approving "Exact global
  bounds for minimum central circles with prescribed integer radii".”
- “Submissions Waiting for Author's Approval (0)”, “Submissions Being
  Processed (1)”: a manuscript number (taken out at 16:13, see the last
  entry), initial date submitted 15 Dec 2026, status date 15 Dec 2026,
  current status “New Submission”

## 2026-12-15 15:55 — Controls and records

- the comparison now reads each page as its lines of text, its size and
  its number of form XObjects; before, it compared the text with all
  whitespace removed. Run again on both builds, with the same results
- controls: the package PDF against itself; the Paper II PDF; the package
  PDF with pages 10 and 11 exchanged; the second build without its page
  32, and without its page 20. `submission/arxiv_p1_v5/main.pdf` is the
  same file as `submission/p1_jogo/main.pdf` and is no control
- `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`,
  `submission/AUTHOR_ACTIONS_IT.md`, one sentence of `README.md` and this
  dossier written

## 2026-12-15 16:00 — Review of the diff before the commit

- four read-only reviews of the new script and texts (reuse,
  simplification, efficiency, depth of the changes)
- the script now keeps the page texts and the compared triples in two
  lists; every run and control repeated, with the same output and exit
  codes
- two controls added: the package PDF with page 13 in another size, and
  with one more form XObject on page 13. Before, no control differed in
  page size or in the number of figures alone
- records: the ledger said that the items were files of the package,
  while names and sizes are what was read; it now says so, names what the
  page comparison covers and lists what was not compared or read.
  `CURRENT_STATUS.md` names the method and keeps only the submission of
  this task in its header
- `submission/AUTHOR_ACTIONS_IT.md`: the Zenodo item no longer says
  “before step 4”; the SIDMA section says that the cover letter of
  Paper II calls Paper I an unpublished preprint; Section 0 says that the
  AI-use statement of Paper I went out as printed. Its opening lines and
  row 0 still count five uploads and two approvals: left for the author
- the PDF comparison of the task of 2026-12-11 is not used here: by its
  code it asks for equal page counts, pairs pages by index and compares
  streams by digest, while Editorial Manager compiles the source again
  and adds pages of its own. It was read, not run

## 2026-12-15 16:13 to 16:28 — Manuscript number taken out, records joined

- written by `TASK-20261215__paper_ii_sidma_submission`, which commits
  this dossier together with its own: the author asked for one commit and
  for the manuscript numbers to stay out of the repository
- the number that Editorial Manager assigned was written in six places of
  this dossier and in five places of the tracked files. It is gone from
  each; where a number is still mentioned, the text says that one is
  assigned and not recorded in this repository. In this log only the
  entry of 15:47 was changed, and only for this
- what the Paper II submission made out of date was rewritten by that
  task: `CURRENT_STATUS.md`, now the status of that task; the question,
  one gate and the next task in [`TASK_STATUS.md`](TASK_STATUS.md); the `README.md`
  sentence; the status paragraph of the ledger; and in
  `submission/AUTHOR_ACTIONS_IT.md` the title, the opening lines, rows 0
  and 2, Sections 0 and 2 and the last section
- the time of the approval, about 15:47, is now in the ledger paragraph
  and in `AUTHOR_ACTIONS_IT.md`. It is the heading of the entry above,
  approximate as the head of this log says
