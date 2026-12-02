# Final delivery: evidence

One section per gate of [PLAN.md](PLAN.md). Commands were run in this task
unless a line says otherwise. Local environment: Windows 11, Python 3.14.3
(`pythoncore-3.14-64\python.exe`), python-flint 0.9.0, numpy 2.4.3, scipy
1.17.1, mpmath 1.3.0, pytest 9.0.2, TinyTeX (TeX Live 2025). Every command
ran with `PYTHONPATH=src` from the root of the checkout under test, because
the `ringmin` package installed in this Python points at another directory.

## Gate 3a: test suites and verifiers on the two heads

Heads: Paper I `review/p1-square-radii` @ `9c973a8`, Paper II
`review/p2-square-radius-project` @ `b999f9f`. Run 2026-12-01, 11:18–11:22 UTC.

| Command | Paper I head | Paper II head | Checks | Coupled to production code |
|---|---|---|---|---|
| `python -m pytest` | exit 0, `101 passed` | exit 0, `110 passed, 1 skipped, 4 subtests passed` | unit and regression tests | yes |
| `python verify.py --start 3 --stop 8 --skip-frontier` | exit 0, all PASS | exit 0, all PASS | incumbents and local optimality; a smoke check | no |
| `python scripts/frontier_logs.py restore` then `python verify.py --start 3 --stop 14` | exit 0, `frontier=PASS` for `n = 3..14` | exit 0, same | historical frontier evidence, 12 restored logs | no |
| `python -I -S verify_global_brackets.py` | exit 0 | exit 0 | linear brackets `n = 3..14`, both endpoints | no |
| `python -I -B independent_check/fable_proofcheck` | exit 0, `46 items, 0 failures` | exit 0, `28 items, 0 failures` | proof-check items of November 2026 | no |
| `python -I -S paper_assets/paper_ii_journal/verify_package.py` | n/a | exit 0, 38 + 26 payload hashes | package integrity | no |
| `python -I paper_assets/paper_ii_journal/verify_math.py --with-lp` | n/a | exit 0 | bounded LP certificates, S1 controls | no |
| `python -I -B independent_check/p2` | n/a | exit 0, `130 passed, 0 failed` | referee clean-room checks (#15) | no |
| `python -I -B -m unittest discover -s independent_check/p2` | n/a | exit 0, 4 tests | same | no |
| `python -I -B -m unittest discover -s independent_check/p2_lp_example` | n/a | exit 0, 6 tests | worked LP example (#17) | no |
| `python -I -S -B independent_check/p2_squared/check.py` | n/a | exit 0, `PASS offline arithmetic and finite checks` | square-radius bounds (#16), 5,118,400 pairs | no |

Without the restore step, `verify.py --start 3 --stop 14` exits 1 with
`progress log missing` for every `n`. The progress logs are not tracked;
README.md documents the restore step. This is the documented behaviour of a
fresh clone, not a failure of the certificates.

Both worktrees were clean (`git status --short` empty) after the runs.

Not checked by this gate: that the witnesses and bounds are right
independently of the repository's own checkers (gate 3b); hosted CI on the
integrated tree (gate 5); other builds of the Windows Python alias. Only
the one Python build installed on this machine was available, so that item
of CURRENT_STATUS.md stays unverified. Hosted CI runs on Linux.

## Trial merge (preparation for gate 5)

In a throwaway checkout, `origin/main` merged with `--no-ff` first with the
Paper II head and then with the Paper I head. Both merges were automatic,
with no conflict. On the merged tree `python -m pytest` gave
`152 passed, 1 skipped, 4 subtests passed`, and the verifiers of the table
above exited 0. The trial commits were never pushed.

## Gate 2a: independent review of the rate theorem (PR #25)

Verdict **ACCEPT**. A fresh agent received the note, the SIDMA draft and the
repository, wrote its own code, and read the sprint's logs only after its
verdicts. [Report](reviews/REVIEW_RATE.md), [scripts and logs](reviews/rate).

| Item | Verdict | Class |
|---|---|---|
| Theorem 1 (two-parameter bound; `-M <= b_n^Q - nE <= (5/2) M sqrt(n log2 n)`) | ACCEPT | exact theorem for `n >= 2^11` and `n <= 33`; computer-certified finite result for `34 <= n < 2^11` |
| Corollary 2 and the split of ranges | ACCEPT | the written argument gives `< 2.4326 sqrt(n log2 n)` for `n >= 2^11` and fails at `2^10` |
| Corollaries 3–5 | ACCEPT | proved corollaries; they inherit the computer-checked range |
| `rate_theorem_section.tex` | ACCEPT with four required changes | states what the note proves, no strengthening |

The reviewer's exact tests: the rounding lemma run as an algorithm on 4,160
instances; inequality (3.4) on 3,885 brute-force cases; the finite range by
the integer inequality `2^(4B^2) <= n^(25n)`; the consecutive-radii
inequality against the certified `R*(n)`, `3 <= n <= 14`. The reviewer notes
that no brute force can test the upper bound informatively for small `n`;
the verdict on Theorem 1 rests on the proof.

Required changes, all applied in `paper_assets/journal_p2_sidma/sections/rate.tex`:
the finite computation names its script and is bounded (`rho <= 13`,
`34 <= n < 2^11`, trivial bound for `n <= 33`); the section is input after
`sections/words`; the two stale sentences of `main.tex` are reworded;
"by at most" replaces "by less than" (case `M = 0`). Recommended changes
applied: the monotonicity sentence, the remark on the non-left-continuous
template, renamed blocks and lists, the completed proof of the type lemma.

Not verified by the reviewer: `prop:cert-upper`, `prop:lower` and the
brackets for `R*(n)` (imported), `thm:profile-law` beyond estimate
(`eq:profile-change`).

## Gate 2b: independent review of the seam-onset law

[Report](reviews/REVIEW_SEAM.md), [scripts and logs](reviews/seam).

| Item | Verdict | Class |
|---|---|---|
| A. `s_1 = 8`, `s_k = 4k+5` (`2 <= k <= 5`), `s_k = 4k+6` (`6 <= k <= 5000`) | ACCEPT | computer-certified finite result, conditional on `thm:seam` part 2 |
| B. The law for all `k` (`research/SUPNICK_SEAM_SEQUENCES.md` and the bridge notes for `k = 4, 5, 6`) | ACCEPT | exact theorem; 109 exact gates recomputed; induction on `k` from the bridge at `k = 6` |
| C. A theorem in the manuscript | ACCEPT only if the proof for `k >= 4` ships with the paper | — |

Own recomputation with Arb at 128 bits for all `k <= 5000`, a pure-integer
verifier for `k <= 400`, all 18,910 certificate records re-certified. Arb is
trusted for `400 < k <= 5000`. `EVENTUAL_SUPNICK_SEAM_ONSET.md` was not
reviewed beyond one identity.

Decision for the manuscript: the proof for `k >= 4` is not transposed into
Paper I, because that would lengthen it materially. The law enters as a
remark that points to the archived proof notes and the interval certificate;
`thm:seam` keeps `k = 1, 2, 3`.

## Gate 3b: from-scratch rechecks

Fresh agents, own code (exact rationals, Arb with certified signs), existing
checkers run only afterwards for comparison.

- **Paper I.** [Report](reviews/RECHECK_P1.md), [scripts](reviews/recheck_p1).
  All 47 upper witnesses of the linear family (`n = 3..14`) and the 12
  `linear_NN.json` witnesses pass the exact all-pairs test and a Cartesian
  interval test. Table 5 (square radii): all 12 upper witnesses pass; the
  lower-bound exclusion was re-run completely for every `n = 3..14`, with
  direct enumeration of all orders for `n <= 12` as a second confirmation.
  Every printed endpoint equals the artifacts. Not re-run: the linear lower
  bounds (covered by `P1-V5` of the November proof check) and the direct
  enumeration for square `n = 13, 14`.
- **Paper II.** [Report](reviews/RECHECK_P2.md), [scripts](reviews/recheck_p2).
  `C_* < 0.140958576058` and `C_2 < 0.088581212993`: all 5,118,400 pairs of
  each certificate in exact integers, strict ceilings with a rational lower
  bound for `pi`. Square-radius lower bound (SM13): proof re-derived, closed
  form exact in `Q(sqrt 2)`. Worked LP example: optimal value `37/162` by
  weak duality on all 46,656 words. 25 consistency checks of printed
  numbers: no mismatch.

Negative controls of both rechecks rejected every corrupted input.

## Gate 3c: bibliography, URLs, SHAs, tags

- **Paper I.** [Report](reviews/P1_BIBCHECK.md). 16 of 16 entries exist;
  metadata compared field by field; no false attribution. Fixes needed:
  `hales`, `klemz`, `szabo-bounds`, `tucker`, `supnick`, `alt`,
  `ringmin-archive`; `paper-ii` must cite the public version that contains
  the results it is cited for; `\GeneralRadiiCommit` is a placeholder; the
  general-radii files are not in the Zenodo record.
- **Paper II.** [Report](reviews/P2_BIBCHECK.md). 18 of 18 distinct works
  exist; no over-claim. Fixes needed: three links depend on the missing
  tag; the frozen archive that arXiv v3 names (`4b3721d`, SHA-256
  `81923e4e…`) is not on the line; no repository URL is visible in print;
  supplement entry `paper` has a wrong title; `walters` DOI returns 404 at
  the publisher; `supnick` lacks pages; Remark 6.2 quotes an Arb interval
  without citing Arb.

Not read in full by either check: Supnick 1957 (JSTOR challenge page).

## Gate 2c: accepted material in the manuscripts

- **Paper II.** `paper_assets/journal_p2_sidma/sections/rate.tex` is the
  new Section 5 (Theorem 5.1, Corollary 5.2, Lemmas 5.3 and 5.4,
  Remark 5.5), with the four required and the recommended changes of the
  review. [`MATH_DIFF.md`](../../paper_assets/journal_p2_sidma/MATH_DIFF.md)
  lists every change. `independent_check/p2_rate/check.py` (standard
  library, 9 s): exit 0, R1–R4 and three controls. The regression test
  `test_rate_theorem_statement_and_its_arithmetic` pins the statement, the
  ranges and the imported labels and replays the checker.
- **Paper I.** Remark 5.3 after Corollary 5.2, as decided under gate 2b.
  [`MATH_DIFF.md`](../../paper_assets/journal_p1_jogo/MATH_DIFF.md). The
  regression test lists the 21 replacements of this delivery and proves
  that the JOGO text equals the reviewed text with exactly those applied.

## Gate 4: editor-facing pass

Two agents read the drafts as handling editors and fetched the journals'
pages on 2026-12-01: [JOGO](reviews/EDITOR_P1.md), [SIDMA](reviews/EDITOR_P2.md).
Both judged the desk-reject risk HIGH as the drafts stood and MEDIUM after
their edits, for reasons of positioning and finish, not of mathematics.

| | Proposed | Applied | Not applied |
|---|---|---|---|
| Paper I | 33 edits | all but the renaming of the figure files (the citation order was fixed by moving two citations instead); the date was updated, not removed | title, heading, a concluding section and the other items of [`VOICE_NOTES.md`](../../submission/VOICE_NOTES.md) |
| Paper II | 25 edits | all but those in the next column, several in a shorter or source-corrected form | rewriting the provenance paragraph of the supplement and dropping its four note entries (they now carry URLs); the pointer to two named lemmas of the supplement (replaced by “the supplement”); a text index inside `s1_support.zip`, whose bytes a test pins |

New references went through a separate source check before entering a
manuscript: [Paper I](reviews/P1_NEWREFS.md), 13 entries, three clauses
reworded; [Paper II](reviews/P2_NEWREFS.md), 10 proposed, 8 entered, two
clauses reworded, two entries left out because the clause about them could
be confirmed only in a secondary source.

Recorded and not done, because it needs new mathematics, computation or a
deposit: listed at the end of `VOICE_NOTES.md`.

## Gate 5: integration

| Step | Evidence |
|---|---|
| Merge commits into `integration/final-delivery` | `0c92faa` (Paper II line), `d775453` (Paper I line), `f64e492` (public arXiv versions), `d628cbe` (PR #16 head), `5d07d5f` (PR #17 head) |
| Conflicts | `CURRENT_STATUS.md` (integration side kept, then rewritten); two add/add conflicts in `independent_check/p2_lp_example` (Paper II line kept; `git diff fable/final-p2 HEAD` on that folder is empty) |
| Local run on the integrated tree, 2026-12-01 | `python -m pytest`: 153 passed, 1 skipped, 4 subtests passed. Exit 0 for `verify.py --start 3 --stop 14` (after the restore step), `verify_global_brackets.py`, `verify_package.py`, `verify_math.py --with-lp`, `independent_check/p2` (130 passed), both `unittest` discoveries, `p2_squared/check.py`, `p2_rate/check.py`, `fable_proofcheck` (74 items, 0 failures), `verify_radii_certificate.py --all`, both line certificates, `check_reproducibility.py` |
| Hosted CI, PR #30, head `5597837` | inspected with `gh pr checks 30`: `test` (push), `test` (pull request), `referee-check`, `quadratic-lower-bound`, GitGuardian pass. On the previous head `d2f4c09` the same and `reproduce` (Paper II LaTeX) passed |
| Merge into `main` | `gh pr merge 30 --merge`: `main` = `4f4ed03`, parents `c26400b` and `5597837` |
| Tags | annotated `paper-ii-sidma-r1` and `paper-i-jogo-r1`, both on `4f4ed03`, pushed |
| Cited commits | `git merge-base --is-ancestor <sha> origin/main` true for `6c16af4`, `d93fca9`, `6157a64`, `e99cbd6`, `b70e280`, `7dcad4f`, `4b3721d`, `0d08e13`, `3beb8d7`, `201164c`, `b9b4b49`, `ea59847`, `11f8703`, `1fe5651`, `040d301`, `91ce1cb`, `51dfc1b` |
| Links of the manuscripts | nine repository links fetched after the tags existed: HTTP 200. The archive served at `raw/paper-ii-sidma-r1/.../source_bundle.zip` has SHA-256 `81923e4e…`, the one arXiv v3 names |
| Superseded PRs | #6, #8, #10, #11, #13, #14, #15, #16, #17, #18, #21, #22 closed with a comment that links #30. #4, #7, #9, #12, #25 were marked merged by GitHub when their heads reached `main` |

The manuscripts name the tags, not a commit, so the tags sit on the commit
that contains them. `\GeneralRadiiCommit` is the tag `paper-i-jogo-r1`.

## Gate 6: packages

Built in a clean checkout of the tag with
`python submission/build_packages.py --output-dir <empty directory>` and
copied to `submission/`. `submission/SHA256SUMS` lists the 20 built files.

| Package | Contents built | Check made by the builder |
|---|---|---|
| `p2_sidma/` | `main.pdf` (14 pages, line numbers), `supplement.pdf` (15 pages), `s1_support.zip`, `SMindex.html`, `latex_source.zip`, `figures/` | three linked passes of both documents, BibTeX, clean logs |
| `arxiv_p2_v4/` | `arxiv_p2_v4_source.tar.gz`, `main.pdf` (14 pages, no line numbers), `supplement.pdf` | the tarball is extracted into an empty directory and compiled alone, three passes; its extracted text equals that of the linked build |
| `p1_jogo/` | `main.pdf` (29 pages), `latex_source.zip` (flat), `Fig1.pdf`–`Fig6.pdf` | the journal folder's own `build.py` gates |
| `arxiv_p1_v5/` | `arxiv_p1_v5_source.tar.gz`, `main.pdf` | the tarball is compiled alone from its `.bbl`; its extracted text equals that of the JOGO PDF |

Two builds from two checkouts of the same commit gave identical files.
The texts of each package (form fields, cover letter, declarations, AI-use
statement draft, suggested reviewers, replacement note) are tracked at the
tag.

Local TeX is TeX Live 2025, the version arXiv names. This is not arXiv's
build. Editorial Manager compiles with TeX Live 2018, which was not
available.

## Gate 7: final check by a fresh agent, and revision 2

[Report](reviews/FINAL_CHECK.md). The agent had not seen how the packages
were made.

Passed: a fresh clone of the tag rebuilt all 20 package files
byte-identical to `submission/`; both arXiv tarballs compile as arXiv
would (pdfLaTeX, `main.tex` only, three passes, no BibTeX), with clean
logs, 14 and 29 pages, text equal to the shipped PDFs; no placeholder and
no unresolved reference in any PDF, fonts embedded; titles, abstracts,
keywords, MSC codes, theorem numbers and page counts agree with the package
texts; 79 URLs fetched, the only dead one being
`https://arxiv.org/abs/2609.13630v4`, which does not exist until the author
uploads it; the four e-mail addresses in the reviewer lists are printed on
their source pages; hosted CI green on `4f4ed03`.

Defects found, and what was done:

| Defect | Action |
|---|---|
| Remark 5.3 of Paper I pointed to “the repository revision cited in Section 10”, which names an older commit first; the certificate folder does not exist there | fixed: “at tag `paper-i-jogo-r2`” |
| The tag cited by the manuscripts carried notes meant for the author only, including lines on the earlier editorial history of the manuscripts, which this task had written into `PLAN.md`, two cover-letter drafts and two stored reports | removed from the current tree; revision-2 tags are cut from a tree without them. The lines remain in the history of `main` and under the `-r1` tags. Removing them from history needs a rewrite of `main`, which this task may not do; it is reported to the author |
| SIDMA asks for journal names abbreviated as in Mathematical Reviews | fixed in `references.bib` |
| `s1_support.zip` carries the PDF and vocabulary of the earlier version | disclosed in `SMindex.html`; the archive is not changed, because its manifest and a test pin its bytes |
| The paraphrase of Springer Nature's AI policy in the JOGO draft statement was too lenient | corrected with the policy's own words |
| The JOGO upload table listed `main.bbl` and the PDF twice | corrected |
| SIDMA wording on the day of submission and the “version 4” sentence of the cover letter | corrected in the cover letter notes and in `AUTHOR_ACTIONS_IT.md` |
| Unused `.bib` and `.bst` files in the arXiv tarballs | removed by the builder |
| The Zenodo record cited by Paper I names another journal in its version string and lacks the general-radii certificates | not fixable here (needs the author's accounts); moved from optional to recommended in `AUTHOR_ACTIONS_IT.md` |
| “Ringmin-squared” as a project name in Paper II; full stop in captions; Fig. 4 caption cites Table 4 early | left; listed in `VOICE_NOTES.md` or cosmetic |

Because the manuscripts print the tag name, the corrected manuscripts
carry `paper-ii-sidma-r2` and `paper-i-jogo-r2`. The `-r1` tags stay where
they are and are superseded.

Not verifiable by the final check: SIAM's pages behind a bot check
(editorial policy, instructions, AI policy, masthead), hence the 250-word
and 50-character limits, the earlier-version rule and the name of the
Editor-in-Chief as read there by the earlier agent; arXiv's own
compilation; Editorial Manager's build with TeX Live 2018 and every field
behind both logins; whether the local Springer class files equal the
package of December 2024; the mathematics.

## Revision 2: tags, packages and closing state

| Step | Evidence |
|---|---|
| PR #32, branch `delivery/r2` | hosted checks pass (`test` twice, `referee-check`, `quadratic-lower-bound`, GitGuardian); merged with a merge commit, `main` = `f369c5a` |
| Tags | annotated `paper-ii-sidma-r2` and `paper-i-jogo-r2`, both on `f369c5a`, pushed |
| Links | six of seven tagged links fetched return HTTP 200; one `blob` page answered 503 twice, and the file exists at the tag (`git cat-file -e`) |
| Packages | rebuilt in a clean checkout of the tag; `submission/SHA256SUMS`, 20 of 20 OK |
| Fresh clone | `git clone --depth 1 --branch paper-ii-sidma-r2` from GitHub, then `python submission/build_packages.py`: exit 0, and all 20 files match `submission/SHA256SUMS` |
| Printed tag names | `pdftotext` on the four manuscript PDFs of the packages finds only `-r2` names and no placeholder |
| PR #31 | hosted checks pass on `9ec5aa2`; merged with a merge commit, `main` = `4461214` |

The final-check agent examined the `-r1` packages. The `-r2` packages
differ from them by the changes listed under gate 7; they were rebuilt and
compared by this session, not re-examined by a fresh agent.

## History rewrite, authorized by the author on 2026-12-01

The author authorized a force-push of `main`, the deletion of tags and the
deletion of the three working branches, to remove the author-only lines
from the public history.

| Step | Evidence |
|---|---|
| Backup | full mirror clone made before any change, outside the repository |
| First attempt | `git filter-repo --replace-text` on a fresh clone changed the hashes of old commits as well, including commits cited by the manuscripts. It was discarded before any push |
| Rewrite | a script rebuilt only the 19 first-parent commits that descend from the commit that opened this dossier; 14 trees changed; every other commit keeps its hash |
| Final trees | the tree of `main` and the tree of the `-r2` tags are identical before and after (`git rev-parse <rev>^{tree}`) |
| Cited commits | `6c16af4`, `d93fca9`, `6157a64`, `e99cbd6`, `b70e280`, `7dcad4f`, `4b3721d`, `0d08e13`, `3beb8d7`, `201164c`, `b9b4b49`, `ea59847`, `11f8703`, `1fe5651`, `040d301`, `91ce1cb`, `51dfc1b` are ancestors of the new `main` |
| Search | the removed lines occur in 0 files of the new history and in 42 of the old one (same `git grep` on both) |
| Published | `main` force-pushed with a lease; the four release tags deleted; `paper-ii-sidma-r2` and `paper-i-jogo-r2` recreated on the rewritten commit with their messages; branches `integration/final-delivery`, `delivery/r2`, `delivery/packages` deleted |
| Links | four tagged links of the manuscripts fetched afterwards: HTTP 200 |

Commit hashes of this task's own integration commits quoted earlier in
this file and in the log are those from before the rewrite. On `main` now:
PR #30 is `6c95f29`, PR #32 is `368d173` (both `-r2` tags), PR #31 is
`131413f`. The `-r1` tags no longer exist. The packages are unchanged:
their files do not depend on a commit hash.

Not done, and not possible from here: GitHub still serves the old commits
by their hash and on the pages of PRs #30, #31 and #32, because it keeps
the references of pull requests. Removing them needs a request to GitHub
Support from the author's account.

## Follow-up, 2026-12-02: arXiv:2609.13630v4 is public

Engineering fact, read from arXiv's public pages by this session; local
commands, not hosted.

| Check | Evidence |
|---|---|
| Version number | `https://arxiv.org/abs/2609.13630v4` answers HTTP 200; its history ends with `[v4] Tue, 1 Dec 2026 18:34:40 UTC (835 KB)` and v4 is the version shown as current |
| Title | *The minimum central circle for prescribed radius profiles*, as in `submission/arxiv_p2_v4/SUBMIT_HERE.md` |
| Abstract | equal to `submission/arxiv_p2_v4/ABSTRACT.txt` after removing whitespace |
| Comments, categories, MSC | comments equal to `COMMENTS.txt`; `math.MG` with cross-list `cs.CG`; `52C15, 52C26, 90C05, 05B40, 90C27` |
| Ancillary files | `anc/README.txt`, `anc/s1_support.zip`, `anc/supplement.pdf` |
| Reference [28] of Paper I | `pdftotext -layout submission/p1_jogo/main.pdf` shows the entry with the same title and the URL above; `https://doi.org/10.48550/arXiv.2609.13630` redirects (302) to the arXiv record |
| Packages and tags | `sha256sum -c submission/SHA256SUMS`: 20 of 20 OK; both `-r2` tags on `368d173`, an ancestor of `main` |

Not checked: the arXiv API (`export.arxiv.org` answered 403); the listing
or announcement mail of arXiv.

### The PDF that arXiv compiled

The author approved the download. Local comparison by this session.

| Check | Evidence |
|---|---|
| File | `https://arxiv.org/pdf/2609.13630v4`, HTTP 200, 432839 bytes, SHA-256 `a74a0c05...9267543e` as served on 2026-12-02; creator `arXiv GenPDF` |
| Pages | 14, as `submission/arxiv_p2_v4/main.pdf` |
| Text | `pdftotext -layout` on both files, all whitespace removed, compared page by page: one difference, the stamp `arXiv:2609.13630v4 [math.MG] 1 Dec 2026` that arXiv prints on page 1 (35 characters of 31907) |

This compares extracted text. It does not compare figures, fonts or
layout, and it does not cover the ancillary files.

## Follow-up, 2026-12-02: the index of supplementary materials

Engineering fact, observed by this session on SIDMA's submission site with
the author logged in.

| Check | Evidence |
|---|---|
| Symptom | the site refused `SMindex.html` of the `-r2` package three times (once uploaded by the author by hand), and the same bytes named `.txt`: the upload request answers HTTP 403 and the page reports that the file could not be uploaded |
| Cause | a copy that differs only in the sentence quoting the command `python -I -S verify.py` is accepted (HTTP 200). A copy with SIAM's template skeleton and that sentence unchanged is refused |
| Change | the sentence now reads: run `verify.py` in `lower_supplement/` as its `README.md` describes. The command is on line 26 of that README inside `s1_support.zip`. The file also follows SIAM's template skeleton (`<html><body>`, no doctype or head). No other word changes |
| Same bytes | the file the site serves back has 1757 bytes and SHA-256 `505d556e...80c1fb22`, equal to `submission/p2_sidma/SMindex.html` |
| Scope | `paper_assets/journal_p2_sidma/SMindex.html` and `submission/p2_sidma/SMindex.html` change on `main`; one line of `submission/SHA256SUMS`. No manuscript, PDF, archive or tag changes; the arXiv packages do not contain this file |

Consequence: `p2_sidma/SMindex.html` is the one package file that a build
from tag `paper-ii-sidma-r2` does not reproduce. The other 19 checksums are
unchanged.

Not checked: which rule of the site's filter matched; only the sentence was
isolated.

## Follow-up, 2026-12-02: revision 3 of the Paper II tag

Engineering fact. No mathematical statement changes.

| Check | Evidence |
|---|---|
| Policy | <https://epubs.siam.org/artificial-intelligence>, version 2.0, effective May 2026, read in a browser by this session on 2026-12-02. It asks that the report of AI use carry the statement “The authors assume responsibility for all content.” |
| Change in the article | `paper_assets/journal_p2_sidma/main.tex`: the last sentence of the Acknowledgment; five occurrences of the tag name, now `paper-ii-sidma-r3`. The author approved the sentence in the session |
| PDF | `python paper_assets/journal_p2_sidma/build.py`: `main.pdf` 14 pages, `supplement.pdf` 15 pages and byte for byte as before. `pdftotext -layout` of the old and new `main.pdf` differ in the line with the tag name and in the Acknowledgment sentence, nowhere else |
| Package | `python submission/build_packages.py --output-dir <empty folder> --only p2-sidma`: of the files of `p2_sidma/`, two checksums change, `main.pdf` (`1ea7edbe...d2fd5156`) and `latex_source.zip` (`7ba081c1...dd89c9d7`). `sha256sum -c submission/SHA256SUMS`: 20 of 20 OK |
| Not rebuilt | `submission/arxiv_p2_v4/` (the public version 4, built at `-r2`), `submission/arxiv_p1_v5/`, `submission/p1_jogo/`; their 13 checksums are unchanged |
| Tests | `python -m pytest tests/test_journal_p2_sidma.py tests/test_journal_p2_v4.py tests/test_journal_p1_jogo.py tests/test_journal_p1_v5.py tests/test_paper_ii_package.py`: 39 passed. Full suite, `python -m pytest`: exit code 0, 153 passed and 1 skipped by count of the progress marks |
| Environment | Windows 11, Python 3.14.3, pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025); local, production-coupled |

The regression test fixes the new Acknowledgment as the reviewed sentence
with two replacements: the opening that names the tools and the closing
statement. `test_repository_links_use_the_release_tag` requires every
tagged link of the article to name `paper-ii-sidma-r3`.

Not checked: how the journal's system renders the PDF; the JOGO form.

### Merge, tag and build from the tag

| Check | Evidence |
|---|---|
| Hosted checks | pull request #33, head `7ee8f27`: `CI` (push and pull request), `Paper II independent verification`, `Paper II quadratic lower bound` all completed with success, read with `gh pr checks 33` before the merge |
| Merge | merge commit `bec5184`, parents `94b9c75` and `7ee8f27` |
| Tag | annotated tag `paper-ii-sidma-r3`, object `546eb84`, on `bec5184`; `git ls-remote origin` shows both |
| Build from the tag | `git clone --depth 1 --branch paper-ii-sidma-r3 https://github.com/falker47/ringmin` into an empty folder, then `python submission/build_packages.py --output-dir <empty folder> --only p2-sidma`: exit code 0, article 14 pages, supplement 15 pages; the seven files of `p2_sidma/` match the seven lines of `submission/SHA256SUMS` |
| Tagged links of the article | the four addresses of the article that name `paper-ii-sidma-r3` (one under `raw/`, three under `tree/`) answer HTTP 200 |
| Journal draft | the draft on SIDMA's submission site serves an article file of 430938 bytes with SHA-256 `1ea7edbe...d2fd5156`, equal to `submission/p2_sidma/main.pdf`. Nothing was submitted by this session |

Not checked: hosted checks on the commit that records this section, which
run after it is pushed.
