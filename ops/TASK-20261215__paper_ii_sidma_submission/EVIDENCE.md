# Evidence

## Environment

```text
repository_head=909635d (main, equal to origin/main at startup)
working_tree=not clean at startup: the uncommitted record of TASK-20261215__paper_i_crosslist_jogo_submission
platform=Windows 11 (x86_64), Git Bash
python=3.14.3, pytest 9.0.2, curl
dependency_source=the environment installed on this machine; nothing installed in this task
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| Paper II was submitted to the SIAM Journal on Discrete Mathematics on 2026-12-15 at 15:53 local time (UTC+1) | engineering fact, by the author's report | the author's statement to this task on 2026-12-15 | no | the journal's site was not read after the submission, and no message of the journal was read |
| The submitted manuscript is that of the tag `paper-ii-sidma-r4` | engineering fact, by the author's report; observed only for the draft at 11:23 | the same statement; at 11:23 the draft held the `main.pdf` of `submission/p2_sidma/` | no | a file of the draft could change between 11:23 and 15:53 |
| At 11:23 on 2026-12-15 the draft held seven files, and four of them (`main.pdf`, `supplement.pdf`, `s1_support.zip`, `SMindex.html`) had the SHA-256 of `submission/SHA256SUMS` for `p2_sidma/` | engineering fact | each file fetched in the page of the draft, in the author's session, and hashed there | no (one reading of pages behind the author's login) | read before this task and recorded from the transcript of the session; cannot be read again without the author's account; `main.pdf` was read back minutes after this same session uploaded it |
| Two more had the SHA-256 of the PDFs of arXiv:2609.13630v3 and arXiv:2607.28654v4 as arXiv served them that morning | engineering fact | the same reading; the two files fetched from arXiv at 11:24:10 | no | same |
| The seventh was a cover letter of two pages made from `submission/p2_sidma/COVER_LETTER.md` | engineering fact | the same reading: the digest of the PDF that the session had uploaded minutes before | no | the PDF is not in this repository; its text is not recorded here |
| `submission/p2_sidma/` and `paper_assets/journal_p2_sidma/` are those of the tag `paper-ii-sidma-r4`, which is on the remote | engineering fact | `git ls-remote --tags`; `git diff` against the tag | yes | the diff is against the local tag, which resolves to the tag object and the commit of the remote; committed tree only, the working copy of `submission/` is covered by `sha256sum -c` |
| No manuscript number of either journal is in the tracked files or in the two dossiers of 2026-12-15 | engineering fact | a search for the shapes of the two numbers | no (a search by the session that took the number out) | finds only strings of the shapes searched |
| Paper I was approved in Editorial Manager at about 15:47 local time | engineering fact | the heading of the entry of the [log of the Paper I task](../TASK-20261215__paper_i_crosslist_jogo_submission/TASK_LOG.md), approximate as that log says; the built PDF was downloaded at 15:45:45 | no | not read in this task |
| Both manuscripts carry the printed statement on the use of AI | engineering fact for Paper I; for Paper II observed in the draft at 11:23, then by the author's report | Paper I: the text comparison of the Paper I task between the PDF built by Editorial Manager and the package PDF. Paper II: the digest of `main.pdf` at 11:23 | no | Paper II: a file of the draft could change between 11:23 and 15:53 |

## The files of the draft at 11:23

| File | Bytes | SHA-256 | Equal to |
|---|---|---|---|
| `main.pdf` | 433897 | `a24e471b…ff17` | `p2_sidma/main.pdf` in `submission/SHA256SUMS` |
| `supplement.pdf` | 395328 | `c3f511b7…1480` | `p2_sidma/supplement.pdf` |
| `s1_support.zip` | 405651 | `6e083d0e…d33d` | `p2_sidma/s1_support.zip` |
| `SMindex.html` | 1757 | `505d556e…fb22` | `p2_sidma/SMindex.html` |
| PDF of arXiv:2609.13630v3 | 343459 | `97e7245f24a30e76555845a0ed6ea7b6f854e53d21c710c57426703ee1acf711` | `https://arxiv.org/pdf/2609.13630v3` at 11:24:10 |
| PDF of arXiv:2607.28654v4 | 406999 | `3768dc87b660fc004c7253f3d187405c84d3842f13395667021ca06fdd682caa` | `https://arxiv.org/pdf/2607.28654v4` at 11:24:10 |
| cover letter | 111788 | `9691eddd914a9da2b3b8abe34627172ded9ff9d320d54b727664701984874842` | the PDF made that morning, not in this repository |

For the four package files the column “Bytes” gives the size of the
tracked file with that digest.

## Commands and checks

Run in this task unless the row says otherwise.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| in the page of the draft, at 11:23, before this task: fetch of each of the seven files and SHA-256 of the bytes | the seven digests of the table above | the files of the draft at that time | the files at the time of the submission |
| `git ls-remote --tags origin "paper-ii-sidma-r4*"` | tag object `38cce28`, commit `7bbb774` | the tag is on the remote | |
| `git diff --stat paper-ii-sidma-r4 HEAD -- submission/p2_sidma paper_assets/journal_p2_sidma` | no output | the tracked package and manuscript are those of the tag | |
| `sha256sum -c SHA256SUMS` in `submission/` | 23 lines OK, before and after the edits | the package files are the tracked ones | |
| `curl https://export.arxiv.org/api/query?id_list=2607.28654` at 16:10 | 200; `http://arxiv.org/abs/2607.28654v5`, updated `2026-12-10T09:02:01Z`, primary `cs.CG`, categories `cs.CG`, `math.OC` | the Paper I record of the cross-list, read a second time; the claim and its evidence are those of the Paper I dossier | the abstract page and the listing, read by the Paper I task |
| `python -m pytest -p no:cacheprovider -rs` with `PYTHONPATH=src`, full suite, local, started at 16:28 on the final text of the four tracked files | exit 0; `149 passed, 6 skipped, 4 subtests passed in 68.68s`. Skipped: five tests that need `pdflatex`, one whose external inputs are not on this machine | the code and the artifacts of the tree; no test reads the four edited files or the dossiers | nothing about the submission; not a hosted run |
| `python verify.py --start 3 --stop 8 --skip-frontier`, local, after the test suite | exit 0; `n=03` to `n=08`, each `incumbent=PASS local=PASS frontier=SKIP` | smoke run of the standalone verifier | not the frontier verification; nothing about the submission |
| search for the shapes of the manuscript numbers of the two journals (`JOGO-`, a letter, digits; `M` and six digits; `#` and four digits) in the four tracked files and in the two dossiers | no match | no number of a journal is written | strings of another shape |
| the journal's site after the submission | not opened | | the status and the files of the submission |

## Artifact and provenance checks

Not applicable: no artifact is written. `submission/p2_sidma/` is read
against `submission/SHA256SUMS` and against the tag.

## Failed checks and negative evidence

- the working tree was not clean at startup: the task stopped before
  editing and asked the author
- the test suite and the verifier were first run at 16:08, while the
  other session was still open and before the edits of this task: exit 0
  both, superseded by the runs of the table
- the journal's site was not opened after the submission
- the review of the diff found ticked gates without evidence in this
  file, one time written as exact and one statement on a number of
  Paper II that nothing supports; the entry of 16:28 of the
  [log](TASK_LOG.md) lists what was changed

## Final diff inspection

Made at 16:30, after the last edit of the tracked files and of the two
dossiers, this section aside.

- `git status --short`: `CURRENT_STATUS.md`, `README.md`,
  `knowledge/PUBLICATION_HISTORY.md` and
  `submission/AUTHOR_ACTIONS_IT.md` modified; the two folders
  `ops/TASK-20261215__paper_i_crosslist_jogo_submission/` and
  `ops/TASK-20261215__paper_ii_sidma_submission/` untracked; nothing else
- complete `git diff` inspected: yes, the four tracked files
- untracked additions inspected directly: yes, the three files of this
  folder and the four of the Paper I folder, read in full
- direct whitespace check for untracked additions:
  `git diff --no-index --check /dev/null <file>` on each of the seven, no
  output
- `git diff --check`: no output
- protected paths unexpectedly changed: none; `sha256sum -c SHA256SUMS`
  in `submission/`, 23 lines OK; `checks/compare_em_pdf.py` of the
  Paper I folder not changed by this task
- generated files unexpectedly changed: none

## Residual uncertainty

The submission of Paper II, its time and the identity of its files rest
on the author's report. The readings of 11:23 predate this task, come
from the transcript of the session and cannot be repeated without the
author's account; `main.pdf` and the cover letter were read back minutes
after the same session uploaded them. The status of the submission, the
fields of the form and any message of the journal were not read. The
tests are local; the hosted CI runs of `909635d` were not read. The
record of Paper I has the limits that its own evidence lists.
