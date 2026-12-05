# Evidence

## Environment

```text
repository_head=34a73ae (main) at start; branch delivery/r4
platform=Windows 11, Git Bash
python=3.14.3 (pythoncore-3.14-64\python.exe for pytest and builds)
tex=pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025), BibTeX 0.99d
pdftotext=xpdf 4.00; pypdf 6.14.2 for the positioned comparison
task_mode=STRICT
```

## The seven sentences of Section 5, rechecked

Notation of `sections/rate.tex`: `k=2^kappa`, `r=2^rho`, `F_l` the blocks
of `r 2^-l` consecutive points, `c(J)` the count vector, `ext(J)` the
extent, `H_l`, `f_J`, `Phi_l`, `d^(l)`, `g^(l)` as in the proof of
Lemma 5.4.

| # | Sentence | Check | Verdict |
|---|---|---|---|
| 1 | Lemma 5.4: every block of `F_l` has `r2^-l` points, so the coordinate sum of `sum h_J c(J)` is `r2^-l sum h_J` | `F_0` has blocks of `r` points; halving `l` times gives `r 2^-l`; the coordinate sum of `c(J)` is the size of `J`. It is the fact behind “summing coordinates gives `sum z_J = 0`” and `H_l = abs(d^(l)) 2^l / r` | correct |
| 2 | `Phi_l` integer; if the support is nonempty `Phi_l` is smaller than its size; in every case `Phi_l <= k-1` | `Phi_l = H_l - sum m_J` is an integer; each `f_J` is in `[0,1)`; the reduced support has at most `k` blocks. An empty support (`d^(l) = 0`) gives `Phi_l = 0 <= k-1`. The old wording “smaller than the size of the support” fails for the empty support | correct |
| 3 | at `l = rho`, at most one support block per type | blocks are single points, count vectors are unit vectors; independent unit vectors are distinct; a type with `d^(rho)_j = 0` has no block, hence “at most” | correct |
| 4 | `C_l`, `C_(rho+1) = 0`, `d^(rho+1) = 0`; level-`l` blocks cost at most `C_l - C_(l+1)` and count `d^(l) - d^(l+1)`; totals at most `C_0` and equal to `d` | reduction keeps the combination and does not raise the cost, so `sum h ext <= C_l`; halving gives `C_(l+1) <= sum f ext`; hence `sum m ext = sum h ext - sum f ext <= C_l - C_(l+1)`; at `l = rho`, `f = 0` because `Phi_rho = 0` and `f >= 0`; counts `sum m c = sum h c - sum f c = d^(l) - d^(l+1)`; both sums telescope | correct |
| 5 | Theorem 5.1: `T = ceil(n/r)` since `r/k` is an integer, hence `n <= Tr <= n+r-1` | `ceil(ceil(n/k)/s) = ceil(n/(ks))` for an integer `s = r/k >= 1`; then `(T-1)r < n` gives `Tr <= n+r-1` | correct |
| 6 | `1 <= k < sqrt n <= r < 2 sqrt n` and `rho < (L+2)/2` | `rho = ceil(L/2) < L/2 + 1`, so `r < 2^(L/2+1) = 2 sqrt n`; these two facts are what `r + n/r <= (5/2) sqrt n` (maximum of `x + n/x` on `[sqrt n, 2 sqrt n]`), `n/k + k rho <= (3/2) sqrt(n(L+2))` (with `k = ct`, `t` in `(2^-1/2, 2^1/2]`, `1/t + t <= 3/sqrt 2`) and `r/k < 2 sqrt(L+2)` use | correct |
| 7 | Remark 5.5: the lower bound is attained for `delta_M`, i.e. `Q = M` | `b_n^Q = (n-1)M`, `E = M`, difference `-M` for every `n`; a single atom `delta_a` with `a < M` gives `-a > -M`, so the old “a single atom” was imprecise | correct |
| 8 | Remark 5.5: the example of a law, `E(mu) = 53M/400`, `b_10^(Q_mu) = 3M/2`, difference `7M/40` | hand proof below; exact checks | correct; added |

After the [independent review](reviews/REVIEW_R4.md) the author approved
four additions, which entered in the wording the review asked for:

| # | Addition | Check | Verdict |
|---|---|---|---|
| 4a | Lemma 5.4: the halved weights are named `g^(l+1)`; the cost step cites “reduction does not increase the cost and `C_(l+1) <= sum f_J ext(J)`” | the two facts of row 4; at `l = rho` both sides are `0` | correct |
| 8a | Remark 5.5: consecutive points of mark `M` are at distance at least `M`, one point of mark `M/4` fits between two of them, every further one adds at least `M/4`, exactly `M/4` between them | the lower bound below, read one point at a time; outside the extreme marks `M` the first point costs `M/2 >= M/4` | correct |
| 8b | the sample of size `100t`, `t >= 2`, has span `(t-1)M + (49t+1)M/4` | counts `(49t, 50t, t)`; `N_q - N_M + 1 = 49t + 1`; at `t = 1` the span is `51M/4`, hence `t >= 2` | correct |
| 8c | `b_10 = M/2 + 4·M/4 = 3M/2` | one mark `M`, five marks `M/4`: the gap next to `M` is at least `M/2`, the four others at least `M/4`; attained | correct |

### Hand proof for the example

Marks `0`, `M/4`, `M`; separations `0`, `M/4`, `M/2`, `M`. Zeros impose
nothing and sit on any point. Take `N_q` marks `M/4` and `N_M` marks `M`.

*Lower bound.* In a feasible placement let `p_1 <= ... <= p_N` be the
marks `M` (`N = N_M`), `j_i` the number of marks `M/4` strictly between
`p_i` and `p_(i+1)`, `j_0` and `j_e` those outside. A mark `M/4` is at
distance at least `M/2` from every mark `M`, two marks `M/4` at least `M/4`
apart. So `p_(i+1) - p_i >= M + (j_i - 1)M/4` when `j_i >= 1`, and `>= M`
always; an end with `j >= 1` marks adds at least `M/2 + (j-1)M/4 >= jM/4`.
For `N >= 2` the span is at least
`(N-1)M + (N_q - (N-1))M/4`. For `N = 1` it is at least `(N_q+1)M/4`
when `N_q >= 1` (both ends occupied give `(N_q+2)M/4`).

*Upper bound.* For `N >= 2` and `N_q >= N-1`: marks `M` at distance `M`
with one mark `M/4` at each midpoint, the last gap widened to
`M + eM/4`, `e = N_q - (N-1)`, holding `e+1` marks `M/4` at spacing
`M/4` from `M/2` after its left end. For `N = 1`: the mark `M` at `0`,
the marks `M/4` at `M/2, 3M/4, ...`. All pair constraints hold.

*The law.* `Q_mu(t) = 0` for `t <= 49/100`, `M/4` for `49/100 < t <= 99/100`,
`M` for `t > 99/100`. At `n = 10`: 4 zeros, 5 marks `M/4`, one mark `M`, so
`b_10 = 6M/4 = 3M/2`. At `n = 100t`, `t >= 2`: counts `(49t, 50t, t)`, so
`b = (t-1)M + (49t+1)M/4 = M(53t-3)/4`; by Lemma 3.1 the limit of `b_n/n`
exists, so `E(mu) = 53M/400`. Then `3M/2 - 530M/400 = 7M/40`.

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The seven sentences of Section 5 are correct steps of the existing proofs | exact (proof steps) | hand checks above; `checks/check_rounding.py` replays the proof of Lemma 5.4 in rationals and asserts each new sentence | the simulation follows the written proof, not production code | random instances only, `kappa <= 3`, `rho <= 5` |
| Statements of Theorem 5.1, Corollary 5.2, Lemmas 5.3, 5.4 and all labels unchanged | engineering fact | statement digest and label list in `tests/test_journal_p2_sidma.py` equal to those of `main` | — | — |
| `E(mu) = 53M/400`, `b_10^(Q_mu) = 3M/2`, difference `7M/40` | exact (worked example) | hand proof above; `check.py` R5; `checks/check_example.py` (recurrence and an integer-position search that does not use the recurrence) | R5 and the dossier check are two codes; the grid search is independent of the recurrence | exhaustive only on small lists; the general closed form rests on the hand proof |
| arXiv v5 PDF has the text of the SIDMA PDF without line numbers | engineering fact | `checks/compare_positions.py` | independent of the build script | text extraction; see below |

## Commands and checks

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `python -I -S -B independent_check/p2_rate/check.py` | 0; R1 54444 triples (now with `T = ceil(n/r)`), R2, R3, R4, three controls; R5: closed form equal to a search over all orders on 109 lists (control with a wrong constant fails), `b_10 = 3M/2` by search, counts `(49t, 50t, t)` and span `M(53t-3)/4` for `2 <= t < 50`, the case `t = 1`, `(b_n+M)/n >= 53M/400` for `2 <= n <= 2000`, difference `7M/40` | the arithmetic of the proof of Theorem 5.1 and the example | the analytic steps; spans of long lists come from the hand-proved closed form; `E(mu)` is the limit of that form, not a search |
| `python -I -S -B ops/TASK-20261205__paper_ii_r4_arxiv_v5/checks/check_rounding.py` | 0; 648 random instances; the instrumented run had 487 support reductions, 934 levels with empty support, `Phi` up to 2 | each new sentence of the proof of Lemma 5.4 on random placements | a proof for all instances |
| `python -I -S -B ops/TASK-20261205__paper_ii_r4_arxiv_v5/checks/check_example.py` | 0; closed form equal to both minimizers; `(b_n+M)/n >= E` and `b_n - nE >= -M` for `2 <= n <= 5000` | the example by two minimizers | lists longer than 10 marks (closed form by hand) |
| `python -m pytest -q` (whole suite, after the four additions) | 0; 154 passed, 1 skipped | every test of the repository | — |
| `python -m pytest tests/test_journal_p2_sidma.py -q` | 9 passed | protected text, statements digest, new sentences, tag links, replay of R5 | — |
| `python paper_assets/journal_p2_sidma/build.py` | `main.pdf` 14 pages, `supplement.pdf` 15 pages, logs clean; supplement byte for byte unchanged | the SIDMA build | — |
| `pdftotext` word diff of the SIDMA `main.pdf`, revision 3 against 4 | only the seven sentences with the four additions, the tag name, moved line numbers and running heads | that nothing else changed in print | — |
| `python submission/build_packages.py --only p2 --output-dir <empty>` | 0; SIDMA 14 + 15 pages; arXiv linked 14 + 15, standalone 14; `SM1.1`, `SM13.1` | both Paper II packages; arXiv tarball compiled alone equals the linked build | arXiv's own compilation |
| `pdftotext` word diff of `arxiv_p2_v4/main.pdf` against `arxiv_p2_v5/main.pdf` | the seven sentences, the Acknowledgment sentence of revision 3, the tag name, extraction-order artifacts | what v5 changes with respect to v4 | — |
| `checks/compare_positions.py submission/p2_sidma/main.pdf submission/arxiv_p2_v5/main.pdf` | 0; 14 pages; all 4669 text chunks of the arXiv PDF found in the SIDMA PDF with the same text at the same position (0.1 pt, 0.2 pt for rounding of the reported origin); SIDMA-only chunks: 14 review banners, 465 line numbers alone and 67 glued after a chunk; one sum sign reported with another origin, drawn in the text object of a line number | same text without line numbers | glyph shapes |
| `sha256sum -c submission/SHA256SUMS` | 23 of 23 OK | packages as tracked, `arxiv_p2_v4/` unchanged | — |

## Artifact and provenance checks

- `paper_assets/journal_p2_sidma/main.pdf` and `submission/p2_sidma/main.pdf`:
  SHA-256 `a24e471b2a5fa235b2e0c87367cbe200b6d5a4fd3d7bbbfbf82a1fa75457ff17`,
  from `build.py` and from `build_packages.py` alike.
- `submission/p2_sidma/latex_source.zip`:
  `eb07141d41de5a6d28ea5100380fbee9af1821440efb88931e42f62453d9a295`.
- `submission/arxiv_p2_v5/arxiv_p2_v5_source.tar.gz`:
  `a3ebdd247335269468d4496d0746f9fe3400c13f74b7f935425bf6489478aed0`;
  `main.pdf`: `489a8cd56cd47cb53d185568eb553206818688c7dcb8540faefe9b7e9054c7f6`;
  `supplement.pdf`: `72bc7c9c…eea0`, the same file as in `arxiv_p2_v4/`.
- Earlier builds of this task, before the four additions, had other
  hashes; none of them was committed.
- Rebuild from the tag: recorded below after the merge.

## Independent review

A Claude agent with a fresh context received the diff of `rate.tex` and
`check.py` against `main`, the article sources and a list of questions,
not the conclusions of this task. First report: every changed sentence
correct, verdict ACCEPT WITH CHANGES (name `g^(l+1)` and cite the second
fact of the cost step; justify the example's spans; say in `check.py` what
rests on the hand proof). The author chose to apply the changes; they are
rows 4a and 8a–8c above. Second report on the new diff: ACCEPT. Both
reports are in [`reviews/REVIEW_R4.md`](reviews/REVIEW_R4.md). The review
is by an AI agent; no human has checked these steps.

## Failed checks and negative evidence

- Two first attempts of the dossier example check failed on a wrong
  expectation in the test itself (`t = 1` has a single mark `M`), not on
  the claim; fixed in the check.
- A first text comparison of the SIDMA and arXiv PDFs with `pdftotext
  -layout` showed sub- and superscripts in a different order (`bnQ` and
  `bQn`) because the line numbers shift the columns; the positioned
  comparison replaced it.

## Final diff inspection

Before the pull request: `git status --short` lists only the paths of
this task; the complete diff was read; `git diff --check` and
`git diff --cached --check` exit 0; the untracked text files have no
trailing whitespace. Paper I, `paper_assets/journal_p1_jogo/`,
`submission/p1_jogo/`, `submission/arxiv_p1_v5/`, `submission/arxiv_p2_v4/`
and `paper_assets/arxiv_replacements/` have no change.

## Residual uncertainty

No human referee has checked the proof of Theorem 5.1 or the new
sentences. arXiv's compilation is recorded below. The announced v5 is not
yet observed: its version number, PDF and metadata are the next task.

## Merge, tag and build from the tag

| Check | Evidence |
|---|---|
| Hosted checks | pull request #34, head `24a59fe`: `referee-check`, `quadratic-lower-bound` and `GitGuardian Security Checks` passed before the merge; the two `test` jobs were still running when the pull request was merged. Read after the arXiv submission with `gh pr checks 34` and `gh run list --commit`: both `test` jobs passed, and the `CI` runs on `7bbb774`, `c4244bb`, `64d4456` and `Paper II LaTeX` on `7bbb774` completed with success |
| Merge | merge commit `7bbb774`, parents `34a73ae` and `24a59fe`, made with `gh pr merge 34 --merge` |
| Tag | annotated tag `paper-ii-sidma-r4`, object `38cce28`, on `7bbb774`; `git ls-remote origin` shows both |
| Build from the tag | `git clone --depth 1 --branch paper-ii-sidma-r4 https://github.com/falker47/ringmin` into an empty folder, then `python submission/build_packages.py --output-dir <empty folder> --only p2`: exit code 0; SIDMA 14 + 15 pages; arXiv 14 + 15 pages, standalone 14; `SM1.1`, `SM13.1`. The ten files of `p2_sidma/` and `arxiv_p2_v5/` match their ten lines of `submission/SHA256SUMS` |
| Same text without line numbers | `checks/compare_positions.py` on the two `main.pdf` built from the tag: exit code 0, 14 pages, 4669 chunks, 14 review banners, 465 + 67 line numbers, no other difference; one sum sign drawn in the text object of a line number |
| Tagged links of the article | the four addresses that name `paper-ii-sidma-r4` (one under `raw/`, three under `tree/`) answer HTTP 200 |

## arXiv replacement, v4 to v5

Observed in the author's Chrome, logged in by the author, on 2026-12-05.

| Check | Evidence |
|---|---|
| Start | `https://arxiv.org/user`: no replacement draft listed; Replace on `2609.13630` opened `submit/8480306`. License pre-selected and kept: arXiv.org perpetual, non-exclusive license 1.0. Contact data as stored, confirmed; Submittal Agreement accepted |
| Upload | `submission/arxiv_p2_v5/arxiv_p2_v5_source.tar.gz` alone, on an empty file list. arXiv lists the 16 files of the tarball and the ancillary files `README.txt` (1 KB), `s1_support.zip` (396 KB), `supplement.pdf` (381 KB); in the tarball they are 643, 405651 and 390270 bytes, and `supplement.pdf` and `s1_support.zip` equal the package files by SHA-256 |
| Review | compiler pdflatex, TeX Live 2025, top level `main.tex`, no file marked for deletion. Notice: `siamplain` missing; the `.bst` is not needed, since `main.bbl` is in the tarball |
| Compilation | “Submission processed OK”; log: `Output written on main.pdf (14 pages, 428961 bytes)`, one package warning (`epstopdf`: shell escape not enabled) |
| Preview PDF | `https://arxiv.org/submit/8480306/view`, HTTP 200, `application/pdf`, 434384 bytes, SHA-256 `642537eb5933651e34dc140eb7d775261badafd2b28b149e33473a1fdab2ed5b`, served unchanged after the metadata step. Downloaded for the comparison the task asks for |
| Pages | 14, page size 486 × 720 pt, as `submission/arxiv_p2_v5/main.pdf` |
| Text | `pdftotext` on both, whitespace removed, page by page: only page 1 differs, by the stamp `arXiv:submit/8480306 [math.MG] 5 Dec 2026` (37 characters); without it the texts are equal |
| Positions | `checks/compare_positions.py` with the arXiv PDF as the first file: all 4669 chunks of the package PDF at the same position with the same text; the only extra chunks are the stamp |
| Metadata | title, authors, abstract (SHA-256 of the field equal to `ABSTRACT.txt` without its final newline), MSC classes, empty report number, journal reference, DOI and ACM class: as filled in from v4, kept. Categories `math.MG`, cross-list `cs.CG` |
| Comments | arXiv refused the 455 characters of the first `COMMENTS.txt` (“cannot be longer than 400 characters”). `COMMENTS.txt` was shortened on `main` to 398 characters (the example is named, not described; “Code and certificates” became “Code”); the field holds that text (same SHA-256) |
| Submission | after the author's yes in the chat, Submit on the preview page; the account page shows “Article submitted” and `submit/8480306`, “Replacement of 2609.13630”, status “submitted”. Time of the click about 13:45 (Europe/Rome) |

Not checked: the announced version, its number and its abstract page;
arXiv's HTML conversion beyond its “Success” notice; figures and fonts of
the PDF, which the text comparison does not cover.
