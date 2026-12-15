# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1). Those given to the second are the modification
times of the downloaded files; the others are approximate.

## 2026-12-15 11:00 — Startup

- repository HEAD: `407a607`, equal to `origin/main`; working tree clean
- files read: `AGENTS.md`, `CURRENT_STATUS.md`,
  `submission/p2_sidma/SUBMIT_HERE.md`, `submission/arxiv_p2_v5/` (texts),
  `submission/SHA256SUMS`, the dossier and the two scripts of
  `TASK-20261211__paper_i_arxiv_v5_public`, the status, evidence and
  review of `TASK-20261205__paper_ii_r4_arxiv_v5`, the Paper II paragraphs
  of `knowledge/PUBLICATION_HISTORY.md`
- task mode: STRICT
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: arXiv's API or HTML showing a field in another form than
  the one stored

## 2026-12-15 11:07 — The public record

- `sha256sum -c SHA256SUMS` in `submission/`: 23 lines OK
- fetched between 11:07:01 and 11:07:08: the API answer, `/abs/2609.13630v5`,
  `/abs/2609.13630`, `/abs/2609.13630v6` (404), the PDF under both
  addresses (one digest), the three ancillary files, the source archive,
  the math.MG listing of the day
- first run of the metadata comparison: every field equal except the
  abstract of the API, 1296 characters against 1315. The run stopped
  there on a `UnicodeEncodeError` of the console; run again with
  `-X utf8`. Cause of the difference: the API writes `\mu` and `\pi` as
  `μ` and `π`, nine times, and drops the space after `\pi` in `(\pi kr)`.
  The abstract page gives the stored string, equal to `ABSTRACT.txt`. The
  script of this folder compares the API field in that form and reports
  the raw difference

## 2026-12-15 11:09 — PDF, ancillary files, source

- PDF comparison with the script of the Paper I task, unchanged:
  `RESULT: PASS`, 14 of 14 pages on every comparison, 31 of 31 ToUnicode
  maps identical in bytes, 14 pages of identical text
- the three ancillary files have the digests of the members under `anc/`
  of the package tarball
- source archive: first version of the comparison reported
  `00README.json` as different and exited 1. The two files are the same
  JSON value; arXiv writes a space before each colon. The script now
  parses a `*.json` member whose bytes differ and reports `SAME JSON`
- controls of both scripts run (identical pair; swapped pair; the v4
  package)

## 2026-12-15 11:27 — Records

- revision 4 stays as it is; no file of the manuscript or of a package
  is written
- `knowledge/PUBLICATION_HISTORY.md`, `submission/AUTHOR_ACTIONS_IT.md`,
  `CURRENT_STATUS.md` and this dossier written

## 2026-12-15 11:30 — Review of the diff before the commit

- four read-only reviews of the new scripts and texts (reuse,
  simplification, efficiency, depth of the changes)
- the metadata script printed the list of categories and the license
  link without comparing them, while the records said “field by field”.
  Both are now rows that can fail; run again, `RESULT: ALL EQUAL`, and
  on the API answer of 2607.28654, `DIFFERENCES`
- two expressions of the scripts simplified, with the same output
- records: the day of the announcement is no longer inferred from the
  `Last-Modified` header; `CURRENT_STATUS.md` points to the ledger for
  the result instead of repeating it
