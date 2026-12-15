# Evidence

## Environment

```text
repository_head=909635d (main, equal to origin/main at startup)
platform=Windows 11 (x86_64), Git Bash; arXiv's public pages over HTTPS, no login; Editorial Manager in the author's browser session
python=3.14.3, pypdf 6.14.2, curl
dependency_source=not applicable (no package code run)
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| arXiv:2607.28654 has the primary category `cs.CG` and the cross-list `math.OC` | engineering fact | arXiv API: categories `cs.CG`, `math.OC`, primary `cs.CG`; abstract pages: subjects “Computational Geometry (cs.CG); Optimization and Control (math.OC)” | yes, arXiv's own records | read on 2026-12-15 at 14:29 UTC |
| The math.OC listing of Monday 14 December 2026 has the record as a cross-list from `cs.CG` | engineering fact | the math.OC page of recent listings: the record is the last entry under “Mon, 14 Dec 2026”, marked “(cross-list from cs.CG)” | yes | the page of recent listings read on 2026-12-15, not the mailing of that day |
| v5, dated 2026-12-10 09:02:01 UTC, is still the latest version, with the title, author, abstract, comments and MSC classes of the package | engineering fact | [`compare_public_metadata.py`](../TASK-20261211__paper_i_arxiv_v5_public/checks/compare_public_metadata.py) of the task of 2026-12-11: `RESULT: ALL EQUAL`; `/abs/2607.28654v6` answers 404 | yes (arXiv's record against the tracked files) | that script prints the license link and does not compare it |
| Paper I is submitted to the Journal of Global Optimization: a manuscript number is assigned (not recorded in this repository), initial date submitted 15 Dec 2026, status “New Submission” | engineering fact | Editorial Manager, author's session: the answer to the approval and the list “Submissions Being Processed for Author” | no (one reading of pages behind the author's login) | cannot be read again without the author's account; no message of the journal was read |
| The items of the submission are `main.tex`, `Fig1.pdf` to `Fig6.pdf`, `sn-jnl.cls`, `sn-mathphys-num.bst`, `references.bib` and a link to the tag `paper-i-jogo-r3` | engineering fact | step “Attach Files” after the removal of `main.pdf`: 11 items; the size listed for each file equals that of the package file to 0.1 KB; the link is printed on the last page of the built PDF | no | names and sizes; the uploaded files were not downloaded and compared |
| The PDF that Editorial Manager built has 33 pages; its pages 2 to 32 have the lines of text, the page size and the number of figures of the 31 pages of `submission/p1_jogo/main.pdf` | engineering fact | [`checks/compare_em_pdf.py`](checks/compare_em_pdf.py): `RESULT: PASS` | yes (Editorial Manager's own compilation; the script shares no code with the build of the package) | one extractor (pypdf); the spaces inside a line and what a figure draws are not compared; no rendered page |
| The first build had a page saying that `main.pdf` could not be opened and processed; the build that was approved has none | engineering fact | the same script: `FAIL` with page 33 on the first build, no such page on the second | yes | Editorial Manager gives no reason for the failure |

## Commands and checks

All run in this task. `DL` is a folder outside the repository with the
files fetched from arXiv and the two PDFs downloaded from Editorial
Manager, the first of them when the draft was prepared, before this task
(see the [log](TASK_LOG.md)); `TMP` holds the altered copies made for the
controls.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `git status --short`; `git ls-remote origin refs/heads/main` | clean; `909635d29a288b8a282b9cdef3cbcab4a016a915`, equal to `HEAD` | the starting state | |
| `curl https://export.arxiv.org/api/query?id_list=2607.28654` | 200, 3242 bytes, SHA-256 `800e5462…6260c`; one entry, `http://arxiv.org/abs/2607.28654v5`, updated `2026-12-10T09:02:01Z`, primary category `cs.CG`, categories `cs.CG`, `math.OC` | the categories and the latest version | |
| `curl https://arxiv.org/abs/2607.28654`, `…/abs/2607.28654v5`, `…/abs/2607.28654v6` | 200, 200, 404; the first two equal once `2607.28654v5` is written `2607.28654` in both; subjects “Computational Geometry (cs.CG); Optimization and Control (math.OC)”; cited as `arXiv:2607.28654 [cs.CG]` | v5 is the latest and the default; `cs.CG` is the primary category | |
| `python -I -X utf8 ../TASK-20261211__paper_i_arxiv_v5_public/checks/compare_public_metadata.py DL/api.xml DL/abs_v5.html submission/arxiv_p1_v5` | exit 0, `RESULT: ALL EQUAL`: title 77 characters, abstract 1444, comments 353, author, primary category, MSC 40, on the API and on the page; `all categories: ['cs.CG', 'math.OC']`; submission history ending with `[v5] Thu, 10 Dec 2026 09:02:01 UTC (99 KB)`; journal reference, DOI, report number, ACM class absent | the cross-list changed no other field | the license, which the script prints (`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`) without comparing |
| `curl "https://arxiv.org/list/math.OC/recent?skip=0&show=2000"` | 200, 421553 bytes; headings “Tue, 15 Dec 2026 (showing 96 of 96 entries)”, “Mon, 14 Dec 2026 (showing 45 of 45 entries)”, “Fri, 11 Dec 2026 (…)”; `arXiv:2607.28654` is entry [141], the last of 14 December, “(cross-list from cs.CG)”, with the title of v5 | the listing that carried the cross-list | the cs.CG listing, where a cross-list does not appear |
| `sha256sum -c SHA256SUMS` in `submission/` | 23 lines OK | the reference is the tracked package | |
| Editorial Manager, “Submissions Waiting for Approval by Author”, before the changes | one draft: the title of the manuscript, date submission began 15 Dec 2026, status “Needs Approval” | the draft that was approved | |
| `python -I -X utf8 checks/compare_em_pdf.py DL/first_build.pdf submission/p1_jogo/main.pdf` | exit 1, `RESULT: FAIL`; 34 pages (1290258 bytes, SHA-256 `03bb20ec…ba20`); manuscript on pages 2 to 32, 31 of 31 equal; page 33: “Your PDF file "main.pdf" cannot be opened and processed. … Reason:” (empty) “… Author-compiled PDF of the manuscript (for reference) … attachment to manuscript;main.pdf”; page 34: the link to the supporting data | the state of the draft as it was prepared | |
| Editorial Manager, “Edit Submission”, step “Attach Files” | 12 items; `main.pdf`, 621.8 KB, “attachment to manuscript”, ticked alone and removed; 11 left: `main.tex` 71.3 KB, `Fig1.pdf` 6.4, `Fig2.pdf` 7.7, `Fig3.pdf` 8.2, `Fig4.pdf` 9.7, `Fig5.pdf` 16.2, `Fig6.pdf` 16.5, `sn-jnl.cls` 54.5, `sn-mathphys-num.bst` 62.7, `references.bib` 10.1, and an external item “Link(s) to supporting data” | what the submission holds | the bytes of the uploaded files |
| `unzip -l submission/p1_jogo/latex_source.zip` | `main.tex` 72983 bytes, `Fig1.pdf` 6525, `Fig2.pdf` 7928, `Fig3.pdf` 8365, `Fig4.pdf` 9915, `Fig5.pdf` 16630, `Fig6.pdf` 16921, `sn-jnl.cls` 55857, `sn-mathphys-num.bst` 64164, `references.bib` 10358, `main.pdf` 636698: each the size listed above when divided by 1024 and rounded to 0.1; `main.bbl` is the one file of the archive that was not uploaded with them | the sizes agree with the package | equal size is not equal content |
| Editorial Manager, “Build PDF for Approval” | status “Building PDF”, then “Needs Approval” | | |
| `python -I -X utf8 checks/compare_em_pdf.py DL/second_build.pdf submission/p1_jogo/main.pdf` | exit 0, `RESULT: PASS`; 33 pages (1095957 bytes, SHA-256 `4ff183ed…d61e`) against 31 (SHA-256 `4307f863…bbf4`); manuscript on pages 2 to 32; page size 595.28 by 841.89 points; 6 figures; equal pages 31 of 31; no page with the failure notice | the PDF that was approved carries the manuscript of the package | rendered pages; the content of the figures |
| the same run, pages outside the manuscript | page 1: “Journal of Global Optimization”, the title, “--Manuscript Draft--”, an empty manuscript number, article type “Manuscript”, the six keywords, corresponding, first and only author Maurizio Falconi, “Independent Researcher”, “Parma, ITALY”, empty funding information, and the abstract with the formulas in plain text. Page 33: “Repository at tag paper-i-jogo-r3 (certificates, verifiers); linear certificate also at doi:10.5281/zenodo.22849826”, `https://github.com/falker47/ringmin/tree/paper-i-jogo-r3` | the metadata that the form prints | the fields it does not print |
| Editorial Manager, “Approve Submission”, confirmed | “Thank you for approving "Exact global bounds for minimum central circles with prescribed integer radii".” | the approval was taken | |
| Editorial Manager, “Submissions Being Processed for Author” | one submission: a manuscript number (not recorded in this repository), the title, initial date submitted 15 Dec 2026, status date 15 Dec 2026, current status “New Submission”; the main menu shows 0 submissions waiting for approval, incomplete or sent back | number, date and status | |
| control: `compare_em_pdf.py submission/p1_jogo/main.pdf submission/p1_jogo/main.pdf` | exit 0; manuscript on pages 1 to 31; 31 of 31 | the script passes an identical file | |
| control: `compare_em_pdf.py DL/second_build.pdf submission/arxiv_p2_v5/main.pdf` | exit 1; “page 1 of the package PDF is not in the Editorial Manager PDF” | the script fails another paper | |
| control: `compare_em_pdf.py DL/second_build.pdf TMP/package_pages_10_11_exchanged.pdf` | exit 1; 29 of 31; different `[10, 11]` | the script sees the order of the pages | |
| control: `compare_em_pdf.py TMP/second_build_without_page_32.pdf submission/p1_jogo/main.pdf` | exit 1; 30 of 31; different `[31]` | the script sees a missing last page | |
| control: `compare_em_pdf.py TMP/second_build_without_page_20.pdf submission/p1_jogo/main.pdf` | exit 1; 18 of 31; different `[19, …, 31]` | the script sees a missing inner page | |
| control: `compare_em_pdf.py DL/second_build.pdf TMP/package_page_13_letter_size.pdf` | exit 1; 30 of 31; different `[13]`; the text of that page is the one of the package | the script sees a page size | |
| control: `compare_em_pdf.py DL/second_build.pdf TMP/package_page_13_one_more_form.pdf` | exit 1; 30 of 31; different `[13]`; figures 7; the text of that page is the one of the package | the script sees the number of form XObjects | |

The two PDFs of Editorial Manager and the saved arXiv answers are not
added to the repository; the full digests of the two PDFs are under
“Artifact and provenance checks”.

## Artifact and provenance checks

- artifact path: `submission/p1_jogo/main.pdf`,
  `submission/p1_jogo/latex_source.zip` (read only)
- generating source/command: built at `paper-i-jogo-r3` in
  `TASK-20261209__paper_i_jogo_r3`; not rebuilt here
- input/version: arXiv:2607.28654v5 as served on 2026-12-15; the draft and
  the submission as shown by Editorial Manager on 2026-12-15
- generation commit: not applicable
- schema/hash: package files equal to `submission/SHA256SUMS`; first
  build
  `03bb20ecb782e6f55999dc2d22f97de8f894f40d340b50865ce75f31f061ba20`;
  second build
  `4ff183eda814cc65952e1e786d5f47ffb9d71d969b266500efb0b3d2b7fbd61e`
- independent verifier: arXiv's records; Editorial Manager's compilation
- reproducibility limitation: the pages of Editorial Manager are behind
  the author's login, and the PDF it serves after the approval may carry
  the manuscript number and so another digest

## Failed checks and negative evidence

- Editorial Manager could not process the author-compiled `main.pdf` and
  gave no reason. The file is the one of `submission/SHA256SUMS`; why
  Editorial Manager cannot open it was not investigated
- the first version of the comparison reported 0 of 31 equal pages: it
  took the manuscript to be the last 31 pages of the built PDF, while one
  page of Editorial Manager comes before it and one or two after
- the same version stopped on a `UnicodeEncodeError`: the console of this
  machine cannot print `−`. Run again with `-X utf8`
- no page is equal as extracted, whitespace included: the two builds
  differ in the spaces that pypdf puts around formulas. The lines are
  compared with the whitespace removed
- `submission/arxiv_p1_v5/main.pdf` has the digest of
  `submission/p1_jogo/main.pdf`, so it cannot serve as a pair that must
  fail
- no renderer on this machine: no pixel comparison

## Final diff inspection

- `git status --short`: the four changed files and this folder, nothing
  else
- complete `git diff` inspected: yes
- untracked additions inspected directly: yes, the four files of this
  folder read in full
- direct whitespace check for untracked additions:
  `git diff --no-index --check /dev/null <file>` on each, no output
- `git diff --check`: no output
- protected paths unexpectedly changed: none; `sha256sum -c SHA256SUMS`
  in `submission/`, 23 lines OK
- generated files unexpectedly changed: none
- after this inspection, and before the commit,
  `TASK-20261215__paper_ii_sidma_submission` took the manuscript number
  out of this dossier and of the tracked files and added the record of
  the Paper II submission; the inspection of the diff that is committed
  is in [its evidence](../TASK-20261215__paper_ii_sidma_submission/EVIDENCE.md)

## Residual uncertainty

The statements on Editorial Manager rest on one reading of pages behind
the author's login. The uploaded files are identified by name and size,
not by content; that they are the package files is supported by the built
PDF, whose 31 pages have the text of the package PDF. No page was
rendered. The cover letter, the declarations and the other answers of the
form were entered before this task and were not read in it. The hosted CI
runs of `909635d` were not read.
