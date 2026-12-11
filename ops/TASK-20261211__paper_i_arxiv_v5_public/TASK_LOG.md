# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1). Those given to the second are taken from the
clock of the command; the others are approximate, to the few minutes.

## 2026-12-11 08:33 — Startup

- repository HEAD: `de34765` in the working copy, one commit behind
  `origin/main` (`882fa5f`, the submission task). The folder named by the
  author was not there. Working tree clean; `git pull --ff-only origin
  main` moved the local branch to `882fa5f` with no merge commit
- files read: `AGENTS.md`, `CURRENT_STATUS.md`, the three files and the
  three scripts of `TASK-20261210__paper_i_arxiv_v5_submission`,
  `knowledge/PUBLICATION_HISTORY.md`, `submission/arxiv_p1_v5/` (texts),
  `submission/AUTHOR_ACTIONS_IT.md`, the templates
- task mode: STRICT
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: a stale public mirror; arXiv's HTML showing a field in
  another form than the one stored

## 2026-12-11 08:35 — The public record

- arXiv API, `id_list=2607.28654` (feed time `2026-12-11T07:35:51Z`):
  entry `2607.28654v5`, updated `2026-12-10T09:02:01Z`
- `/abs/2607.28654v5` and `/abs/2607.28654`: 200, the same page apart
  from the version in its addresses; `/abs/2607.28654v6`: 404
- first run of the metadata comparison: every field equal except the
  comments on the abstract page, 333 characters against 353. Cause: the
  page shows the repository URL as a link with the text “this https URL”.
  The script now puts the link target back; the API gives the field as
  stored, equal from the first run
- cs.CG listing “new” (08:41): “Showing new listings for Friday, 11
  December 2026”, the record is entry [5] of the replacements
- titles of v1 to v4 read from their abstract pages

## 2026-12-11 08:36 — The public PDF

- `https://arxiv.org/pdf/2607.28654v5` fetched at `07:36:52Z`: 643327
  bytes, `Last-Modified: Fri, 11 Dec 2026 02:27:59 GMT`; the unversioned
  address serves the same bytes
- first version of the comparison: the 31 page content streams and all
  font programs of the package PDF present; 127 streams in common, the
  number the earlier dossier has for the preview PDF
- the earlier dossier's `compare_pdf_text.py` stops here with a
  `UnicodeDecodeError`: the `pdftotext` of this machine (Xpdf 4.00) writes
  Latin-1 unless told otherwise. That script is left as it is; the text
  comparison is part 3 of the new one, with `-enc UTF-8`
- second version, with font dictionaries, ToUnicode tables, links and
  text: failed on page 1 (links) and on 14 pages (ToUnicode, text). Read
  one by one:
  - page 1: the public PDF has one link more, on the stamp, to
    `https://arxiv.org/abs/2607.28654v5`
  - 16 maps have one to four entries more; the maps of CMEX10 and CMEX9
    have 143 more and another target for 20 codes, all of them from the
    Private Use Area (U+F8E6 to U+F8FE) to the standard pieces of large
    delimiters (U+239B to U+23AD, U+23D0)
  - the text differs by the characters those entries produce, and by the
    order in which the extractor emits the lines around them
- the criteria were then written down as they stand in the script: links
  of the reference must be in the public page; a ToUnicode table may only
  add codes or replace private-use targets; the text of a page may only
  gain characters that the public maps alone produce. With them: PASS
- this is more than the earlier dossier recorded (“ToUnicode maps with a
  few more entries”, one of 18 read). Its own limitation said so; the
  ledger is corrected in this task
- controls: the package PDF against itself, PASS, 154 of 154 streams; the
  arguments swapped, FAIL on page 1 (content, fonts, XObjects, links) and
  one font program missing; the Paper II package PDF, FAIL

## 2026-12-11 08:42 — Cross-list, stopped at the login

- in the author's Chrome, `https://arxiv.org/user` in a new tab answered
  with arXiv's login page. Nothing was typed. The tab is left open on
  that page for the author

## 2026-12-11 08:48 — Handoff

- final state: `READY_FOR_REVIEW`
- files changed: this folder; `knowledge/PUBLICATION_HISTORY.md`,
  `CURRENT_STATUS.md`, `submission/AUTHOR_ACTIONS_IT.md`,
  `submission/arxiv_p1_v5/SUBMIT_HERE.md`
- unresolved items: the cross-list `math.OC`
- exactly one next atomic task: as in [`TASK_STATUS.md`](TASK_STATUS.md)

## 2026-12-11 08:50 — Cross-list requested, after the author's login

- the author logged in at arXiv in the open tab and said so in this
  task; the session never saw a password
- the account page listed no pending submission (the replacement
  `submit/8505486` is no longer under “Article Submissions”) and the two
  articles the account owns
- the “Cross” action of 2607.28654 opened `submit/8513069/cross`, “Add a
  cross list to 2607.28654”, with the title, author, abstract and
  comments of v5, primary “Computational Geometry (cs.CG)” and no cross
  list. The form has two selections and two buttons, and no
  certification or agreement
- selected “Mathematics”, then “Optimization and Control” (`math.OC`).
  “Add” answered “Cross-list categories saved.” and the page showed
  “Cross lists: Optimization and Control (math.OC)”. Then “Submit cross
  list”
- the account page answered “Cross list submitted” and lists
  `submit/8513069`, type “Cross list of 2607.28654”, status “submitted”
- arXiv API at 08:52 (`2026-12-11T07:52:08Z`): 2607.28654v5 still has the
  category `cs.CG` alone

## 2026-12-11 08:54 — Second handoff

- final state: `READY_FOR_REVIEW`
- files changed after the first commit (`e65e617`): this folder;
  `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`,
  `submission/AUTHOR_ACTIONS_IT.md`,
  `submission/arxiv_p1_v5/SUBMIT_HERE.md`
- unresolved items: the announcement of the cross-list
- exactly one next atomic task: as in [`TASK_STATUS.md`](TASK_STATUS.md)
