# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

## 2026-12-09 11:30 — Startup

- repository HEAD: `398a5192efb3bc18afad6ede77005af0a87092d0` on `main`
- working-tree state: clean
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`,
  `paper_assets/journal_p1_jogo/` (`main.tex` in full, `references.bib`,
  `numbers.tex`, `build.py`, `MATH_DIFF.md`, `REFEREE_NOTES.md`),
  `tests/test_journal_p1_jogo.py`, `docs/referee/proofcheck-2026-11.md`,
  `independent_check/fable_proofcheck/` (runner, `p1_supnick.py`),
  `paper_assets/general_radii/` (`README.md`, `METHOD_NOTE.md`,
  `RESULTS.md`), `research/fable_sprint_2026-11/` (seam note and verifier
  headers), `submission/build_packages.py`, the texts of both Paper I
  packages, and the sections of `knowledge/PUBLICATION_HISTORY.md` and
  `knowledge/FIXED_ORDER_THEORY.md` that name Paper I and the seam
  certificate
- task mode: STRICT (paper change, with target version revision 3)
- public records read on this date: the arXiv abstract page of 2609.13630
  lists `[v5] Sat, 5 Dec 2026 12:46:29 UTC` as the latest version; the page
  of 2607.28654 lists v4 as the latest; the Zenodo record 22849826 is the
  release `v1.1.0-dcg-presubmission` of 2026-09-19, one archive file
- expected delta: see `TASK_STATUS.md`
- known risks: a new appendix must not renumber Appendices A to C; the
  regression test compares the whole scientific text with the reviewed
  source through an explicit list of replacements, so every edit needs an
  entry; `pdfinfo` is not on the default `PATH` of this machine

## 2026-12-09 11:45 — Author's choices

- asked the author which of the six proposed items enter the revision
- result: appendix with the proof (not a citation of the survey's theorem
  number); the certificate folder moves to a neutral name; no new Zenodo
  version now; companion cited as v5; Appendix A environments; the
  Section 6 paragraph; abstract, Section 1 and cover letter with texts he
  approves before they are committed

## 2026-12-09 12:30 — Appendix D: proof rechecked and exact checks written

- goal: decide whether the cut-counting proof of the report holds under
  the four-point condition on distinct indices alone
- result: yes. A diagonal chosen from the adjacent entries makes every
  second difference nonpositive; the cost formula, the three bounds on
  the cut counts and the four closed forms for the rank cycle were
  rederived by hand
- checks added: `P1-S8` to `P1-S11` in `p1_supnick.py`, controls `P1-X7`,
  `P1-X8` in `p1_controls.py`; `python -I -B independent_check/fable_proofcheck P1-S P1-X`
  gave 19 items, 0 failures
- interpretation: the proof enters the paper as Proposition D.1

## 2026-12-09 14:00 — Section 3, Remark 5.3, Appendix A, first build

- edits to `main.tex` as listed in `EVIDENCE.md`
- failed attempt: the first build stopped with
  `Final boxes above 1 pt: Overfull \hbox (64.61494pt too wide)` at the
  one-line display of the three diagonal entries in Appendix D; the display
  became a two-line `align*` and the build passed (30 pages)
- the restated theorem of Appendix A prints “Theorem 5.1”; Lemmas A.1 and
  A.2 keep their numbers because the theorem counter is restored after it;
  no `\newtheorem` line was added

## 2026-12-09 18:10 — Certificate folder moved

- `git mv` of the four files from `research/fable_sprint_2026-11/seam/` to
  `research/seam_onset_certificate/`; references updated in the two files
  of the old folder that name them, in its `tamper_controls.py`, in
  `knowledge/FIXED_ORDER_THEORY.md`, `submission/p1_jogo/DECLARATIONS.md`
  and the regression test; a short `README.md` added in the new folder,
  because the paper now sends the reader there
- rerun from the new path: `seam_verify.py --jobs 12` `ALL PASS in 52s`;
  `seam_verify_stdlib.py ... 100` `ALL PASS`, 64376 angle enclosures, 44 s;
  `tamper_controls.py` `ALL 20 CONTROLS BEHAVE AS EXPECTED`

## 2026-12-09 18:50 — Texts approved by the author

- the drafts of the earlier reading were not available to this task; new
  drafts of the abstract opening, two sentences for Section 1, Section 6.6,
  one sentence for Section 10 and two paragraphs of the cover letter were
  shown to the author in their final wording
- result: all four approved as shown
- failed attempt: a helper script passed through a shell heredoc turned
  `\ref` into a carriage return followed by `ef` in one line of `main.tex`
  and later in one line of `MATH_DIFF.md`; the draft build still reported
  no unresolved reference. Both lines were repaired and every changed file
  was checked for lone carriage returns (none)

## 2026-12-09 19:30 — Regression test, MATH_DIFF, package texts

- `REVISION3` in `tests/test_journal_p1_jogo.py` lists 36 replacements;
  applied after `EDITORIAL` and `DELIVERY` they reproduce the manuscript up
  to the last reviewed sentence; Appendix D is pinned by its statement and
  by a digest
- `python -m pytest tests/test_journal_p1_jogo.py`: 7 passed
- full Paper I proof check: 52 items, 0 failures, 44 s

## 2026-12-09 19:55 — Verifier times, notes, second reading started

- both verifiers of Section 10 rerun with wall-clock timing: 3.9 s and
  4.1 s (`verify_global_brackets.py`), 7.3 s and 7.4 s (`--all`); recorded
  in `paper_assets/general_radii/README.md`
- `knowledge/PUBLICATION_HISTORY.md`, `README.md` (tag name),
  `independent_check/fable_proofcheck/README.md` (counts), a `README.md` in
  the new certificate folder
- whole test suite before the last edits: 154 passed, 1 skipped
- an agent that had not written Appendix D was asked to referee it and
  Section 3, read-only

## 2026-12-09 20:05 — Second reading: no error, six fill-ins

- result: no mathematical error; verdict “accept with minor changes”
  (the list and what was done with each item are in `EVIDENCE.md`)
- applied in Appendix D and in the new paragraph of Section 3; four
  remarks on text of the reviewed draft were left unchanged and are
  listed for the author
- failed attempt: with the ranges as subscripts of the two sums, the tag
  (D.3) moved to a line of its own; the ranges became a sentence after the
  display
- failed attempt: `sed -i` rewrote `MATH_DIFF.md` and the regression test
  with LF line endings; both were restored to CRLF before the build (the
  index holds LF in either case)
- regression digest and counts recomputed: Appendix D is 4,473 characters
  of 65,714

## 2026-12-09 20:15 — Final builds and checks

- `build.py`: 31 pages, 3 passes, no unresolved reference, no box over 1 pt
- `submission/build_packages.py --only p1` into an empty folder, files
  copied over the tracked ones, four lines of `SHA256SUMS` updated;
  `sha256sum -c`: 23 lines OK, Paper II lines unchanged
- final test and verifier results: see `EVIDENCE.md`
- state: `READY_FOR_REVIEW`

## 2026-12-09 20:08 — Correction of the times above

- the times in several headings of this log were written by estimate. By
  the timestamps of the session (Europe/Rome): startup from 09:48 to
  09:51, and the author's choices arrived at about 11:50; the entries
  headed 12:30, 14:00 and 18:10 record work done between 11:53 and 12:05;
  the texts were put to the author at 12:09 and approved at about 19:45
  (heading 18:50); the entry headed 19:30 is of 19:50 to 19:53; the second
  reading reported at 20:01 (heading 20:05); the final builds and checks
  ran from 20:03 to 20:05 (heading 20:15). Commit `f67537f` is of 20:06.
  The order of the entries is right.

## 2026-12-09 23:31 — The author's choices on the earlier drafts

- the drafts of the abstract, of Section 1 and of the cover letter from
  the earlier reading arrived after commit `f67537f`. Compared with the
  committed texts: the abstract draft has 256 words (the journal allows
  250); the Section 1 draft repeats two sentences of the related-work
  paragraph and drops the pyramid order and the date of the question; the
  letter draft cites a paper on squares in a circle as circle packing
- put to the author at 22:31 with the final wording of each alternative,
  together with the open remark on the proof of Lemma 3.1. Answers:
  abstract unchanged; one sentence of the draft added to Section 1; the
  letter in the draft's form, corrected; the sentence in the proof of
  Lemma 3.1 replaced
- applied at 23:31: two edits in `main.tex`, one entry changed and one
  added in `REVISION3` (37), the three central paragraphs of the cover
  letter replaced; `MATH_DIFF.md` updated (66,009 characters, new digest,
  row for Lemma 3.1). The digest of Appendix D is unchanged
- PDF rebuilt, 31 pages, no unresolved reference, no overfull box; both
  Paper I packages rebuilt and `SHA256SUMS` refreshed, 23 lines OK, the
  Paper II lines unchanged
- one source in the new evidence rows was first written from memory and
  did not match the dossier; replaced by the check that derives (6),
  `P1-K4`, before the commit
