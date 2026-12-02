# Final delivery: log

Append-only. Times are UTC.

- 2026-12-01T10:55Z. Start. Working tree clean on `fable/research-sprint`
  @ `ea59847`. Read AGENTS.md and the task prompt.
- 2026-12-01T10:58Z. `gh pr list --state all`: 29 PRs. Chain of bases and
  heads recorded in [PLAN.md](PLAN.md). `gh pr checks` on #21, #22, #25: all
  pass.
- 2026-12-01T11:00Z. The clone was shallow (`git rev-parse
  --is-shallow-repository` = true), which hid the merge base of the Paper II
  line. `git fetch --unshallow`. Merge bases: Paper I line `c26400b`
  (= `main`), Paper II line `75a2f44`.
- 2026-12-01T11:05Z. Created `integration/final-delivery` from `main`,
  `fable/final-p1` from `9c973a8`, `fable/final-p2` from `b999f9f`
  (worktrees outside the repository folder). Nothing pushed yet.
- 2026-12-01T11:08Z. Started four independent agents: review of the rate
  theorem (#25), review of the seam certificate and the all-`k` note,
  bibliography and link check of Paper I, the same for Paper II.
- 2026-12-01T11:12Z. Started the test suites and every verifier on both
  heads in the background (`PYTHONPATH=src`, runtime `python.exe`).
- 2026-12-01T11:16Z. Started two more independent agents: from-scratch
  recheck of the Paper I upper witnesses `n = 8..14` and Table 5 (square
  radii); from-scratch recheck of the Paper II upper bounds, the
  square-radius lower bound (SM13) and the worked LP example.
- 2026-12-01T11:20Z. Wrote PLAN.md, this log and HANDOFF.md.
- 2026-12-01T11:22Z. Gate 3a: every suite and verifier exits 0 on both
  heads. `verify.py --start 3 --stop 14` needs `scripts/frontier_logs.py
  restore` first, as README.md says; without it the frontier layer reports
  missing progress logs. Details in [EVIDENCE.md](EVIDENCE.md).
- 2026-12-01T11:30Z. Trial merge of both lines into `main` in a throwaway
  checkout: no conflict, `152 passed, 1 skipped`. Not pushed.
- 2026-12-01T11:35Z. PRs #16 and #17 are not ancestors of the Paper II
  head. Their files were copied into the line by `e99cbd6`; two files of
  #16 are absent there (`docs/referee/p2-squared-lower-bound-check.md`,
  `.github/workflows/p2-squared-lower-bound.yml`). Both heads will be
  merged into the integration branch so that their SHAs stay reachable.
- 2026-12-01T11:40Z. Started two editor-facing agents (JOGO, SIDMA), report
  only. Manuscript edits are applied by the main session after the reviews
  of gate 2 return, so that reviewers read unmodified checkouts.
- 2026-12-01T11:50Z. On the trial merge the combined proof check reports
  `74 items, 0 failures` and
  `paper_assets/general_radii/verify_radii_certificate.py --all` passes the
  24 certificates.
- 2026-12-01T12:00Z (approx.). All eight agents stopped on the account's
  usage limit before delivering a report. Their scratch files survived.
- 2026-12-01T12:12Z. Limit reset. Resumed six agents from their saved
  state: the two reviews of gate 2, the two from-scratch rechecks, the two
  bibliography checks. The two editor-facing agents are resumed after the
  mathematical gates return, to keep the usage below the limit.
- 2026-12-01T12:25Z. Gate 3c closed: both bibliography reports delivered.
- 2026-12-01T12:30Z. Gate 3b closed for Paper II; gate 2a closed, rate
  theorem ACCEPT with four required changes to the LaTeX section.
- 2026-12-01T12:40Z. Gate 2b closed: finite seam certificate ACCEPT, all-`k`
  proof note ACCEPT. Decision: remark in Paper I, no new theorem.
- 2026-12-01T12:45Z. The public arXiv versions (Paper I v4, Paper II v3)
  were built on `codex/arxiv-editorial-replacements` (`0d08e13`), which is
  on neither line; arXiv v3 names commit `4b3721d`. Trial merge into the
  trial tree: one conflict (`CURRENT_STATUS.md`), suites pass, and
  `source_bundle.zip` becomes the build that arXiv v3 names. It will be
  merged into the integration branch.
- 2026-12-01T12:55Z. `fable/final-p2`: merged `ea59847` (PR #25) with a
  merge commit; wrote `sections/rate.tex` and
  `independent_check/p2_rate/check.py` (exit 0, 9 s).
- 2026-12-01T13:05Z. Gate 3b closed for Paper I. Reports and reviewers'
  scripts copied to `reviews/`, machine paths removed.
- 2026-12-01T12:43:23Z. Correction: the five entries above dated 12:25Z to 13:05Z carry
  estimated times that run ahead of the clock. Their order is right; all
  of them happened between 12:12Z and this entry.
- 2026-12-01T12:43:23Z. Gate 4 reports delivered (JOGO and SIDMA editor-facing passes):
  desk-reject risk HIGH as the drafts stood, MEDIUM after the proposed
  edits; 33 and 25 edits proposed. New references proposed by both passes
  go through a separate source check before they enter a manuscript
  (`reviews/P1_NEWREFS.md` delivered; the Paper II check is running).
- 2026-12-01T12:43:23Z. `fable/final-p1` @ `1fe5651`: seam remark (Remark 5.3, after
  Corollary 5.2), positioning, citation order, bibliography corrections,
  13 verified new references, declarations, release tag in place of the
  commit placeholder. `python -m pytest` on the line: exit 0. PDF 29 pages.
- 2026-12-01T12:43:23Z. `fable/final-p2` (uncommitted): rate section after
  `sections/words`, `independent_check/p2_rate/check.py`, bibliography
  corrections, abstract, keywords, MSC, footnote, acknowledgment, supplement
  abstract. PDFs build: main 13 pages, supplement 15 pages.
- 2026-12-01T12:43:23Z. `submission/build_packages.py` written and tried on the Paper II
  line: the arXiv tarball compiles alone in an empty directory and gives
  the same extracted text as the linked build.
- 2026-12-01T12:55:31Z. Gate 4 closed. `fable/final-p2` @ `11f8703` and
  `fable/final-p1` @ `1fe5651` pushed. The source check of the references
  proposed for Paper II dropped two entries and reworded two clauses
  (`reviews/P2_NEWREFS.md`).
- 2026-12-01T12:55:31Z. Integration branch: merge commits for `fable/final-p2`,
  `fable/final-p1`, `codex/arxiv-editorial-replacements` (one conflict,
  `CURRENT_STATUS.md`, integration side kept), PR #16 head and PR #17 head
  (two add/add conflicts in `independent_check/p2_lp_example`, Paper II
  line kept; no difference from the line remains).
  `source_bundle.zip` is now the build that arXiv v3 names (SHA-256
  `81923e4e...`).
- 2026-12-01T12:55:31Z. Every suite and verifier on the integrated tree: exit 0.
  `python -m pytest`: 153 passed, 1 skipped, 4 subtests passed.
- 2026-12-01T12:55:31Z. Ledgers updated (asymptotics, certification, fixed-order theory,
  publication history); review notes appended to three research notes;
  two certificate checks added to CI; `CURRENT_STATUS.md` rewritten;
  texts of the four packages, `AUTHOR_ACTIONS_IT.md` and `VOICE_NOTES.md`
  written.
- 2026-12-01T12:59:04Z. PR #30 opened. Hosted checks on `d2f4c09`, inspected with
  `gh pr checks 30`: `test` (push), `test` (pull request),
  `referee-check`, `quadratic-lower-bound`, `reproduce`, GitGuardian:
  all pass.
- 2026-12-01T12:59:04Z. Package builder: text members of every archive now get LF line
  endings on every platform (this checkout has `core.autocrlf=true`).
  Two builds from two checkouts of `d2f4c09` gave 20 identical files.
- 2026-12-01T13:03:07Z. Hosted checks on `5597837` (PR #30): all pass. PR #30 merged with
  a merge commit: `main` = `4f4ed03`. Every commit cited by the
  manuscripts, by the public arXiv versions and by the dossier is an
  ancestor of `main` (`git merge-base --is-ancestor`, 17 commits).
- 2026-12-01T13:03:07Z. Annotated tags `paper-ii-sidma-r1` and `paper-i-jogo-r1` created
  on `4f4ed03` and pushed. Nine repository links of the manuscripts
  return HTTP 200; the frozen archive served under the tag has SHA-256
  `81923e4e...`, the one arXiv v3 names.
- 2026-12-01T13:03:07Z. Packages built in a clean checkout of the tag with
  `python submission/build_packages.py` and copied to `submission/` on
  `delivery/packages`; `submission/SHA256SUMS` lists 20 files.
- 2026-12-01T13:31:16Z. Gate 7: final check delivered (`reviews/FINAL_CHECK.md`). All 20
  package files rebuilt byte-identical from a fresh clone of the tag. Ten
  defects, one of them a wrong revision pointer in Remark 5.3 of Paper I.
- 2026-12-01T13:31:16Z. Own error found by the final check: this task had written lines
  about the earlier editorial history of the manuscripts into `PLAN.md`,
  two cover-letter drafts and two stored reports, in a public repository.
  They are removed from the current tree. They remain in the history of
  `main` and under the `-r1` tags; a history rewrite is outside this
  task's authorization and is left to the author.
- 2026-12-01T13:31:16Z. Branch `delivery/r2`: Remark 5.3 pointer fixed; tag names
  `paper-ii-sidma-r2` and `paper-i-jogo-r2` in manuscripts, tests and
  package texts; MR journal abbreviations in the SIDMA bibliography;
  `SMindex.html` disclosure; package texts corrected; builder leaves unused
  bibliography files out of the arXiv tarballs. PDFs rebuilt.
- 2026-12-01T13:36:32Z. PR #32 (revision 2): hosted checks pass; merged with a merge
  commit, `main` = `f369c5a`. Annotated tags `paper-ii-sidma-r2` and
  `paper-i-jogo-r2` created on `f369c5a` and pushed. Six of seven tagged
  links fetched return HTTP 200; one `blob` page answered 503 twice
  (GitHub side), its `tree` neighbours answer 200 and the file exists at
  the tag (`git cat-file -e`).
- 2026-12-01T13:36:32Z. Packages rebuilt in a clean checkout of `paper-i-jogo-r2` and
  copied to `submission/`; `SHA256SUMS` regenerated, 20 of 20 OK.
- 2026-12-01T13:39:39Z. A fresh clone of `paper-ii-sidma-r2` rebuilt all 20 package files
  with the checksums of `submission/SHA256SUMS`. PR #31: hosted checks
  pass on `9ec5aa2`; merged with a merge commit, `main` = `4461214`.
- 2026-12-01T13:39:39Z. Task closed in state READY_FOR_REVIEW. The remaining actions are
  the author's: `submission/AUTHOR_ACTIONS_IT.md`.
- 2026-12-01T14:50:32Z. History rewrite authorized by the author. Details and checks in
  EVIDENCE.md. `main` and the `-r2` tags now point to rewritten commits
  with the same trees; the `-r1` tags and three working branches are
  deleted. Earlier entries of this log quote hashes from before the
  rewrite.

- 2026-12-02T08:34:31Z. Follow-up named in the handoff. The arXiv abstract page of
  `2609.13630v4` answers HTTP 200 and lists v4, dated 2026-12-01 18:34:40
  UTC, as the latest version; its metadata are those of
  `submission/arxiv_p2_v4/`. Reference [28] of Paper I resolves. Recorded
  in `knowledge/PUBLICATION_HISTORY.md`; `CURRENT_STATUS.md`, the handoff
  and the table of `submission/AUTHOR_ACTIONS_IT.md` updated. No manuscript,
  package file or tag changed; `sha256sum -c submission/SHA256SUMS` gives
  20 of 20 OK.
- 2026-12-02T08:39:55Z. The PDF that arXiv compiled for `2609.13630v4`, downloaded with the
  author's approval: 14 pages; its extracted text equals that of
  `submission/arxiv_p2_v4/main.pdf` apart from arXiv's stamp on page 1.
  Recorded in EVIDENCE.md and in `knowledge/PUBLICATION_HISTORY.md`.
- 2026-12-02T10:23:10Z. With the author logged in on SIDMA's site, the index of
  supplementary materials of the package was refused (HTTP 403). The
  sentence quoting a shell command was the cause; the index now points to
  the README of the archive instead. Source and package copy updated on
  `main`, one line of `SHA256SUMS`; details in EVIDENCE.md. Nothing was
  submitted to the journal by this session.
- 2026-12-02T10:46:28Z. SIAM's policy on artificial intelligence read in a browser for the
  first time. It asks for the statement “The authors assume responsibility
  for all content” with the report of AI use. The author approved the
  change. Branch `delivery/r3`: last sentence of the Acknowledgment of
  Paper II, tag name `paper-ii-sidma-r3` in the article, the test and the
  package texts, a `--only p2-sidma` option of the package builder; PDF and
  SIDMA package rebuilt. Paper I and the arXiv packages are not touched.
- 2026-12-02T10:54:57Z. Pull request #33 merged with a merge commit, `bec5184`, after its
  hosted checks passed. Annotated tag `paper-ii-sidma-r3` on it, pushed. A
  clean clone of the tag rebuilds the seven files of `p2_sidma/` with the
  tracked checksums; the four tagged links of the article resolve. The
  article file of the journal draft was replaced by the new `main.pdf`;
  the draft is not submitted.
