# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1). Times taken from a document are marked as such;
the others are approximate, to the few minutes, and bounded by the events
around them.

## 2026-12-10 00:30 — Startup

- repository HEAD: `de34765`, equal to `origin/main`; clean clone
- files read: `AGENTS.md`, `CURRENT_STATUS.md`,
  `submission/arxiv_p1_v5/SUBMIT_HERE.md`, `submission/AUTHOR_ACTIONS_IT.md`,
  the dossier of `TASK-20261209__paper_i_r3_tag_rebuild`, the templates
- task mode: STRICT
- the task the earlier handoff names starts after the author's upload.
  Upload not made: the arXiv API, read at 00:29 (feed time
  `2026-12-09T23:29:32Z`), gives `2607.28654v4` as the latest version and
  `/abs/2607.28654v5` answers 404; the author's mailbox has no arXiv
  receipt for 2607.28654 after the one of v4 (2026-11-11)
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)

## 2026-12-10 00:35 — Reference and second TeX distribution

- the tarball and `main.pdf` match their lines of `submission/SHA256SUMS`
- the tarball compiled three times with TeX Live 2023 (Debian, pdfTeX
  1.40.25) in an empty directory: exit code 0 each pass, 31 pages
- normalised text equal page by page; one page (27) differs only in the
  order in which the text extractor emits characters. Visible difference:
  the horizontal spacing of display (A.5) on page 21. All 31 page content
  streams differ at byte level from the TeX Live 2025 build
- the comparison scripts are kept under [`checks/`](checks/)

## 2026-12-10, between 00:36 and 00:50 — The author asks this task to make the upload

- the author confirmed that the replacement was not uploaded, then asked
  that it be made here. Login done by the author; the session never saw
  a password
- the author approved in this session: ticking the contact-data
  certification and the Submittal Agreement (text read in full before
  accepting), keeping the license of the record, and pressing Submit if
  the PDF arXiv compiles matches the package; and asked for the
  cross-list `math.OC`
- arXiv opened the replacement `submit/8505486`; the file list of the
  earlier version was empty. Uploaded `arxiv_p1_v5_source.tar.gz` alone
  (97 KB, ten files). arXiv's scan: pdflatex, TeX Live 2025, top-level
  `main.tex`, nothing proposed for deletion; one note, "file not found:
  Orcidlogo.eps" on `sn-jnl.cls`, a static reference of the class that the
  document does not use

## 2026-12-10 ~00:54 — arXiv compiles

- "Submission processed OK", status SUCCEEDED, pdfTeX 1.40.28 (TeX Live
  2025), "Output written on main.pdf (31 pages, 637886 bytes)". Log time
  stamp `9 DEC 2026 23:54` on arXiv's clock. Warnings: the hyperref
  bookmark-level warnings and underfull boxes, as in the local build
- the preview PDF (`/submit/8505486/view`, 642099 bytes) was fetched in the
  page. A first attempt to load pdf.js from a CDN into the arXiv page was
  refused by the session's safeguards and not retried
- instead: every stream of both PDFs inflated and fingerprinted (SHA-256,
  first six bytes) with the same algorithm, in Python for the package and
  with the browser's own `DecompressionStream` and `crypto.subtle` for
  arXiv's PDF; the browser script was first run under Node 22 on the
  package PDF (154 of 154 streams matched) and on the TeX Live 2023 build
  (112 matched), reproducing the Python counts
- result: 127 streams in common; the 31 page content streams of the
  package all present in arXiv's PDF. Details in [`EVIDENCE.md`](EVIDENCE.md)

## 2026-12-10 ~01:00 — Metadata refused

- title, abstract, comments and MSC classes entered from the package files
  and read back by digest. arXiv refused the form: "The Comments field
  cannot be longer than 400 characters". `COMMENTS.txt` has 459. Nothing
  was saved; the task stopped and put two shortened texts to the author

## 2026-12-10 ~10:00 — Author's choice, submission

- the author chose to drop the sentence giving the earlier title (353
  characters; the earlier title stays on v1 to v4)
- the form was reloaded (session still valid; it showed the v4 metadata,
  since nothing had been saved), refilled and read back by digest; saved.
  The preview page showed the new title, the author, the abstract
  rendered without MathJax errors, the comments, the MSC classes, the
  license and the primary category `cs.CG`. Its HTML preview box said
  "Unauthorized. Your session may be expired"; the PDF had been previewed
- Submit pressed under the author's condition, which was met. The arXiv
  receipt (sent `2026-12-10T09:02:03Z`) gives the revision date
  `Thu, 10 Dec 2026 04:02:01 EST` and the announcement at
  `Fri, 11 Dec 2026 01:00:00 GMT`
- the "Cross" action for 2607.28654 then opened the start page of
  `submit/8505486` instead of a cross-list form; nothing was clicked
  there. The account page, read right after, still shows `submit/8505486`
  as "submitted". The cross-list waits for the announcement

## 2026-12-10 10:10 — Handoff

- final state: `READY_FOR_REVIEW`
- files changed: this folder; `submission/arxiv_p1_v5/COMMENTS.txt`,
  `submission/arxiv_p1_v5/SUBMIT_HERE.md`, `submission/AUTHOR_ACTIONS_IT.md`,
  `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`
- unresolved items: the public v5; the cross-list `math.OC`
- exactly one next atomic task: as in [`TASK_STATUS.md`](TASK_STATUS.md)
