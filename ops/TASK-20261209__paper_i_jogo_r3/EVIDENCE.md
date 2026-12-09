# Evidence

## Environment

```text
repository_head=398a5192efb3bc18afad6ede77005af0a87092d0 (main) at start
platform=Windows 11 Home 10.0.26300, Git Bash
python=3.14.3 (pythoncore-3.14-64\python.exe for pytest, builds and checks)
packages=python-flint 0.9.0, sympy 1.14.0, mpmath 1.3.0, pytest 9.0.2
tex=pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025), BibTeX 0.99d
pdf_tools=pdfinfo 25.12.0 (poppler), pdftotext 4.00
task_mode=STRICT
```

## Appendix D, rechecked line by line

Notation of the appendix: `c` symmetric on distinct indices `1..N`,
`D_pq = c_pq + c_(p+1,q+1) - c_(p,q+1) - c_(p+1,q)`, `X(p,q)` the number of
tour edges between `{1..p}` and `{q+1..N}` for `p <= q`.

| # | Step of the proof | Check by hand | Machine check |
|---|---|---|---|
| 1 | The diagonal `c_mm = c_(m-1,m) + c_(m,m+1) - c_(m-1,m+1)` for `1 < m < N`, `c_11 = 2c_12 - c_22`, `c_NN = 2c_(N-1,N) - c_(N-1,N-1)` is well defined for `N >= 3` | `c_22` and `c_(N-1,N-1)` come from the first formula, which needs only `N >= 3`; for `N = 3` both are `c_22` | `P1-S9` builds it for `N = 4..8` |
| 2 | `D_pq <= 0` for all `1 <= p,q <= N-1` | `q >= p+2`: second inequality of (D.1) at `(p,p+1,q,q+1)`. `q = p+1`: zero by the choice of `c_(p+1,p+1)`, `1 <= p <= N-2`. `p = q = 1` and `p = q = N-1`: zero by the choice of `c_11`, `c_NN`. `2 <= p = q <= N-2`: the substitution gives `c_(p-1,p) + c_(p+1,p+2) - c_(p-1,p+1) - c_(p,p+2)`, the first inequality at `(p-1,p,p+1,p+2)`. Symmetry of `D` follows from that of `c` | `P1-S9`: 346 matrices with (D.1) on distinct indices, completed matrix Monge in every case; control `P1-X8`: a zero diagonal does not work |
| 3 | `c_ij = c_i1 + c_1j - c_11 + sum_(p<i) sum_(q<j) D_pq` | telescoping in `p`, then in `q` | part of `P1-S8` |
| 4 | Cost formula (D.3) | the first three terms sum to `2 sum_v c_v1 - N c_11` because every vertex has degree two; `D_pq` has coefficient half the number of ordered adjacent pairs `(i,j)` with `i > p`, `j > q`; for `p <= q` that number is `2(N-q) - X(p,q)`; the pairs `(p,q)` and `(q,p)` with `p < q` add up, the diagonal ones do not | `P1-S8`: identity for arbitrary symmetric integer matrices and every tour, `N = 3..8` |
| 5 | `X(p,q) <= 2p`, `<= 2(N-q)`, and `<= p+N-q-1` for `p < q` | degrees; a proper subset of the edges of one cycle is a forest on `p+N-q` vertices | `P1-S9` compares with brute force over all tours |
| 6 | Edges of the rank cycle have `i+j` in `{N, N+1, N+2}`, and `{p, N-p}` is an edge for `1 <= p < N/2` | read from the edge lists (A.5) with `k = 1`, `n = N`, both parities | `P1-S10`: `N <= 600` |
| 7 | The four values of `X(p,q)` for the rank cycle, and each equals the least applicable bound | case by case as printed; in the case `p+q > N` with `p = q` only the two degree bounds apply | `P1-S10`: `N <= 160`, all `p <= q` |
| 8 | The rank cycle has maximum cost | (D.3) is nondecreasing in every `X(p,q)` because `D <= 0` | `P1-S9`: brute force, `N = 4..8`; control `P1-X7`: with the second inequality alone the rank cycle is not a maximum for `N = 4` |
| 9 | Section 3: (5) gives both inequalities of (D.1) for `c_ij = -theta_R(r_i,r_j)`, strictly | `(a,a',b,b') = (r_i,r_l,r_j,r_k)` gives `c_ij + c_kl < c_ik + c_jl`; `(r_i,r_j,r_k,r_l)` gives `c_ik + c_jl < c_il + c_jk`; `a < a'` and `b < b'` hold in both | `P1-S11`: 120 cases in Arb balls |

### Second reading

An agent that had not written the appendix was given `main.tex` and asked
to referee Section 3 and Appendix D, read-only. Its brief named the points
to check and no expected answer. It is a model, not a human referee. Its
report: no mathematical error; every sentence of the proof holds for all
`N >= 3`; scripts of its own, outside the repository, confirmed (D.3) and
the maximum on 1,456 random and 2,414 enumerated matrices with (D.1),
`N = 3..9`, and that the rank rule of Section 3 gives the edge set (A.5)
for `3 <= N < 400`. Its verdict was to accept with minor changes:

| # | Remark | Action |
|---|---|---|
| 1 | `sigma_(1,N) = sigma*_N` is used but not stated, and the edges read from (A.5) are not listed | stated, with the four kinds of edges and `L = N+1` |
| 2 | the coefficient in (D.3) is computed for `p <= q` only | sentence added: reversing each ordered pair gives `D_qp` the coefficient of `D_pq` |
| 3 | the ranges of `p` and `q` are missing where `X(p,q)` is defined and in (D.3) | added at the definition, in a sentence after (D.3) and before the four cases. Written as subscripts they pushed the tag (D.3) to a line of its own, so the display keeps the short subscripts |
| 4 | the heading “attains every bound” says more than the text below it | it reads “attains the least bound at every cut” |
| 5 | the forest step does not say why there is no cycle | “the only cycle formed by tour edges is the tour itself” added |
| 6 | Section 3 uses “tour” before defining it and does not say `N >= 3` | both added at the start of the new paragraph |
| 7 | in the proof of Lemma 3.1, the sentence on the “analytic extension to the diagonal” (the kernel is defined there already); positivity is not printed beside (5); Section 4 reuses the letter `c`; the direct check of (A.5) in Appendix A is a sketch | text of the reviewed draft outside the items of this revision, left for the author to decide. The author chose to replace the sentence in the proof of Lemma 3.1 (second commit); the other three are unchanged |

After these fill-ins the digest and the counts of the regression were
recomputed and the PDF rebuilt (31 pages, the same numbering).

## Added or reworded sentences and their sources

| Sentence | Source | Verdict |
|---|---|---|
| §1: “At `n = 14` the lower endpoint excludes all 3,113,510,400 classes of cyclic orders” | Table 3, row 14, column “Full classes covered”; `13!/2 = 3,113,510,400` | supported |
| Remark 5.3: for `k <= 5000` interval arithmetic proves `Delta_(k,m-1) > 0 > Delta_(k,m)` and Theorem 5.1 gives `s_k = m` with no equality case | `seam_verify.py` rerun from `research/seam_onset_certificate/`; by Theorem 5.1 the deficit is nonnegative before `s_k` and negative from `s_k` on, so a strict sign change between `m-1` and `m` forces `s_k = m` and excludes equality at `m-1` | supported, computer-certified finite result |
| Remark 5.3: a proof for every `k` is written in the notes named; they are not part of the paper | `research/SUPNICK_SEAM_SEQUENCES.md`, `research/RADIUS4_SEAM_ONSET.md`, `research/RADIUS5_SEAM_ONSET.md`, `research/RADIUS6_SEAM_ONSET.md` exist; their status is owned by `knowledge/FIXED_ORDER_THEORY.md` | the remark claims existence of the notes, not the theorem |
| §6.6: `L_n` and `U_n` are the consecutive multiples of `10^-11` that enclose the numerical optimum of the preprint | computed: for all twelve rows of the original certificate `L_n = floor(R 10^11)/10^11`, `U_n = L_n + 10^-11`, `L_n < R < U_n`, with `R` the 30-digit values of `paper_assets/highprec.csv`, which the corrected preprint (arXiv v2) prints in its appendix table | supported |
| §6.6: the orders tried at `U_n` come from the floating-point search behind that preprint, and each yields a rational placement that passes the exact checks | the replay script takes its trial orders from the tracked frontier files of the earlier search (`ringmin_global_interval_proof.md`: 47 historical frontier orders); the certificate holds 47 Cartesian witnesses, one per trial order | supported |
| §6.6: for square radii the generator takes only `n`, bisects the grid, looks among the insertions into surviving core orders for an order with satisfiable integer difference constraints, and is deterministic | `certify_radii.py`: `auto_bracket`, `seek_order`, `potentials`; `paper_assets/general_radii/README.md` (“The quadratic search uses only `n`”, “The search is deterministic”) | supported |
| §6.6: the original certificate was generated in about 7 s | tracked report `global_interval_replay_20260917T101809Z_3399172f.json`: `total_seconds` 7.319, Windows 11, Python 3.14.3 | supported |
| §6.6: each of the 24 general-radii certificates in at most 4 s | timing table of `paper_assets/general_radii/README.md`: largest entries 2.550 s and 3.993 s | supported |
| §6.6: the two verifiers ran in about 4 s and 7 s | this task, two runs each: 3.9 s and 4.1 s; 7.3 s and 7.4 s (wall clock); now recorded in `paper_assets/general_radii/README.md` | supported; machine-dependent |
| §6.6: no certificate was computed for `n = 15`; the dynamic program has `O(n 2^n)` states; the retained skeletons number 0, 0, 0, 246, 18,660 for `n = 10..14`; how the number continues has not been measured | no run at `n = 15` is recorded in the repository and the roadmap keeps it deferred; §6.3; Table 3 | supported; the paragraph makes no claim about `n = 15` beyond the absence of a certificate |
| §10: the tag, not the archived release, identifies the general-radii files | the Zenodo record 10.5281/zenodo.22849826 is the release `v1.1.0-dcg-presubmission` of 2026-09-19, which predates `paper_assets/general_radii/` | supported |
| Bibliography: companion cited as arXiv:2609.13630v5 | abstract page read on 2026-12-09: `[v5] Sat, 5 Dec 2026 12:46:29 UTC` is the latest version, same title; the abstract of `submission/arxiv_p2_v5/` states the four constants that Paper I quotes | version and title observed; PDF, ancillary files and other metadata of v5 not compared |
| Cover letter: “in a few seconds” | the two verifier times above | supported |
| §1: “Tangency leaves one angle per disk, and for a fixed cyclic order the feasible angles at a given radius form a system of difference constraints (Section 4), so the nonconvexity is concentrated in the choice of the order” | Section 2: a disk tangent to the central circle is fixed by one polar angle; Section 4: at fixed radius and order the conditions (7) are two-sided bounds on differences of angles, and the constraint set expands with the radius | supported |
| Proof of Lemma 3.1: “Formula (6) holds on all of `(0,oo)^2`, the diagonal `a = b` included, so the rectangle may meet the diagonal” | the kernel (2) is `2 arcsin sqrt(ab/((R+a)(R+b)))`, and `ab/((R+a)(R+b))` lies strictly between 0 and 1 for positive `a`, `b`, `R`, so the kernel is smooth there; the derivative (6) does not single out `a = b`; check `P1-K4` of `independent_check/fable_proofcheck` derives (6) symbolically for positive `R`, `a`, `b`, with no condition `a != b` | supported; replaces a sentence of the reviewed draft that spoke of an “analytic extension” |
| Cover letter, second form: 24 instances, up to `3.1·10^9` cyclic orders each; six papers of the journal; “attained through `n = 7` and fails from `n = 8`” | `13!/2 = 3,113,510,400`, twelve brackets in each of Tables 2 and 5; `references.bib` gives the Journal of Global Optimization for `markot21`, `markot19`, `cafieri-messine`, `grosso`, `wang-gounaris`, `fischer-symmetry`; Corollary 5.2: `R*(n) = R_(1,n)` for `3 <= n <= 7`, and for every `n >= 8` the placement of the canonical order at `R_(1,n)` is infeasible | supported |

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| Proposition D.1: under the four-point condition on distinct indices the rank cycle is a maximum tour | exact theorem (classical; proof now in the paper) | the table above | the checks share no code with `src/ringmin`; the reading by a second agent is recorded above | not read by a human referee |
| Theorem 3.2 | exact theorem, statement unchanged | regression test: the statement is not among the replacements | — | — |
| Seam onsets for `k <= 5000` | computer-certified finite result | `seam_verify.py`, `seam_verify_stdlib.py` (`k <= 100`), 20 negative controls | two verifiers that read the cycle definition differently | trusts Arb for `k > 100` |
| Seam onsets for every `k` | not claimed by the paper; Remark 5.3 names repository notes | `knowledge/FIXED_ORDER_THEORY.md` owns the status | — | outside the paper |
| Brackets of Tables 2 and 5 | computer-certified finite results, unchanged | both verifiers of Section 10 rerun | standalone verifiers | — |
| Run times of §6.6 | engineering fact | sources above | — | one machine, wall clock |
| No theorem statement, hypothesis, table body or constant changed | engineering fact | regression test (37 listed replacements, table bodies compared with the exporter) | — | — |

## Commands and checks

All from the repository root unless stated, with
`pythoncore-3.14-64\python.exe`, `PYTHONPATH=src` for pytest, and poppler
on `PATH`.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `python -I -B independent_check/fable_proofcheck P1` | 0; `52 items, 0 failures`, 44 s | 44 checks and 8 controls for Paper I, among them `P1-S8` to `P1-S11`, `P1-X7`, `P1-X8` | finite ranges only; not a proof of a universally quantified statement |
| `python -I seam_verify.py seam_certificate.json --jobs 12` in `research/seam_onset_certificate/` | 0; `ALL PASS in 52s`; smallest certified deficit `2.372e-09` at `(5000, 20006)` | 18,910 records, onsets for `k <= 5000` | `k > 5000` |
| `python -I -S seam_verify_stdlib.py seam_certificate.json 100`, same folder | 0; `ALL PASS`, 64376 angle enclosures, 44 s | onsets for `k <= 100` in exact rationals | `k > 100` |
| `python -I controls/tamper_controls.py` in `research/fable_sprint_2026-11/` | 0; `ALL 20 CONTROLS BEHAVE AS EXPECTED`, 30 s | the verifiers reject tampered inputs, read from the new folder | — |
| `python -I -S verify_global_brackets.py` | 0; `PASS_GLOBAL_BRACKETS`; 908 angle intervals, 47 witnesses, 540 tangencies, 3004 pairs, 6008 inequalities, 268648 explicit and 3374988556 covered classes; 3.9 s and 4.1 s | the original linear certificate (first verifier of Section 10) | — |
| `python -I -S paper_assets/general_radii/verify_radii_certificate.py --all` | 0; 24 lines `PASS`; 7.3 s and 7.4 s | the 24 general-radii certificates (second verifier of Section 10) | — |
| `python -m pytest tests/test_journal_p1_jogo.py` | 0; `7 passed in 3.77s` | scientific text equals the reviewed text with the listed replacements; Appendix D by statement and digest; table bodies; front matter; bibliography; three-pass build | — |
| `python -m pytest` (whole suite) | 0; `154 passed, 1 skipped, 4 subtests passed in 80.48s`; the skip is `tests\test_profile_generalization.py:36: official external setup inputs unavailable` | regression of the repository | hosted CI not read |
| `python paper_assets/journal_p1_jogo/build.py --output paper_assets/journal_p1_jogo/main.pdf` | 0; `PDF pages=31 pdflatex_passes=3 bibtex_runs=1 unresolved=0 max_overfull_pt=0 overfull_above_1pt=0` | three pdfLaTeX passes, BibTeX, no unresolved reference, no box over 1 pt | arXiv's and Editorial Manager's builds |
| `python submission/build_packages.py --output-dir <empty folder> --only p1` | 0; `"arxiv_p1_standalone_pages": 31, "p1_jogo_pages": 31` | both Paper I packages; the arXiv tarball compiles alone to the same text as the JOGO PDF | — |
| `sha256sum -c SHA256SUMS` in `submission/` | 0; 23 lines `OK`; the diff of `SHA256SUMS` has four changed lines, all of Paper I | every package file equals its recorded digest; the Paper II lines are the ones of the previous commit | — |

Numbering in the built PDF, read from its extracted text: the restated
theorem of Appendix A prints “Theorem 5.1 (Fixed-order seam criterion and
persistence)”; “Lemma A.1”, “Lemma A.2”; “Appendix A.2”, “A.4”, “A.5”,
“Appendices A.6.1 and A.6.2”; “part 1”, “part 2”, “part 3”;
“Proposition D.1 (Maximum tour)”; tags (D.1) to (D.3); “pruning (12)”;
“Section 6.5”; no `??`.

## Artifact and provenance checks

- artifact paths: `paper_assets/journal_p1_jogo/main.pdf`,
  `submission/p1_jogo/` (`main.pdf`, `latex_source.zip`, `Fig1.pdf` to
  `Fig6.pdf`), `submission/arxiv_p1_v5/` (`main.pdf`,
  `arxiv_p1_v5_source.tar.gz`)
- generating source/command: the two commands above; the package builder
  ran into an empty folder outside the repository and its output was
  copied over the tracked files
- input/version: the working tree of this task (revision 3)
- generation commit: the commit that carries this file; the release tag
  `paper-i-jogo-r3` is to be created by the author on it or after it
- schema/hash (SHA-256): the three copies of `main.pdf`
  `4307f863eca14ee1506e4fe4f63c200134dc309588e26d385b2c5dcfbc0bbbf4`;
  `p1_jogo/latex_source.zip`
  `2f6a62105000ab79362ee1d85ebb80045882feb2b1af6626f79caa1500bfb61f`;
  `arxiv_p1_v5/arxiv_p1_v5_source.tar.gz`
  `b805bd7c0a6809b068b3e8152e5f15413b8635ebe8ffc9ad878a88e2a3778735`;
  `Fig1.pdf` to `Fig6.pdf` as in the previous commit
- independent verifier: the regression test rebuilds the PDF and the
  upload archive in a temporary folder
- reproducibility limitation: builds are deterministic on this machine
  (`\pdfinfoomitdate`, fixed archive timestamps); a rebuild from a clean
  clone of the tag was not made, because the tag does not exist yet
- moved, not regenerated: `research/seam_onset_certificate/seam_certificate.json`,
  SHA-256 `3ee15c515038d437ba3ef67f1efc74f7936c83eb2d82683be3369dd27572ac84`
  with LF line endings, the value recorded before the move

## Failed checks and negative evidence

- The first build with Appendix D failed: `Overfull \hbox (64.61494pt too
  wide)` at the display of the diagonal entries. Fixed by a two-line
  `align*`.
- A helper script passed through a shell heredoc wrote a carriage return
  in place of the `\r` of `\ref` in one line of `main.tex` and one line of
  `MATH_DIFF.md`. The LaTeX build did not report it. Both lines were
  repaired; every changed text file was then scanned for lone carriage
  returns (none).
- The drafts of the abstract, of Section 1 and of the cover letter that
  the earlier reading had produced did not reach this task. New drafts
  were written and approved by the author in their final wording.
  The earlier drafts arrived after commit `f67537f`. One of them cited
  Montanher et al. (2019), on squares in a circle, as a proof for circle
  packing; the abstract draft had 256 words against the 250 the journal
  allows; the Section 1 draft repeated two sentences of the related-work
  paragraph. The author compared them with the committed texts and
  chose: the abstract stays; Section 1 takes one sentence of the draft;
  the cover letter takes the draft's form, with that citation corrected,
  the problem stated in its first paragraph, “certifies the global
  optimal value” for “determines global optima” and “solved explicitly”
  for “solved in closed form”; the sentence in the proof of Lemma 3.1
  is replaced (row 7 of the second reading).
- No experiment at `n = 15` exists. Section 6.6 therefore says only that
  no certificate was computed and that the growth has not been measured.
- Controls `P1-X7` and `P1-X8` show that neither inequality of (D.1) can be
  dropped for `N = 4` and that the diagonal has to be chosen, not set to
  zero.

## Final diff inspection

- `git status --short`: 31 modified tracked files, 4 renames (the seam
  files), 2 untracked additions (this dossier, the `README.md` of the new
  certificate folder); nothing else
- complete `git diff` inspected: yes, every text file; of the five binary
  files only the digests
- untracked additions inspected directly or with a no-index diff: the four
  files were read in full
- direct whitespace check for untracked additions: by bytes, no trailing
  whitespace, no carriage return, final newline present
- `git diff --check` and `git diff --cached --check`: exit 0, no output
- line endings: every changed text file has one kind of line ending and no
  lone carriage return (byte count)
- protected paths unexpectedly changed: none. `submission/p2_sidma/`,
  `submission/arxiv_p2_v4/`, `submission/arxiv_p2_v5/`, the certificates
  and `Fig1.pdf` to `Fig6.pdf` are not in the diff
- generated files unexpectedly changed: none; the three `main.pdf`, the
  archive and the tarball of Paper I are the intended regeneration

### Second commit: the author's choices on the late drafts

- `python -m pytest tests/test_journal_p1_jogo.py`: exit 0, `7 passed in
  4.10s`; whole suite: exit 0, `154 passed, 1 skipped, 4 subtests passed in
  88.67s`, the same skip as before; `verify_global_brackets.py`: exit 0;
  `verify_radii_certificate.py --all`: 24 lines `PASS`;
  `python -I -B independent_check/fable_proofcheck P1`: exit 0, `52 items,
  0 failures`. All five were run after the rebuild. One equation number
  in `MATH_DIFF.md` and this dossier were edited after the whole-suite
  run; the regression test, which reads `MATH_DIFF.md`, was repeated on
  the final tree (`7 passed in 3.91s`). The seam verifiers were not
  rerun: no file they read changed
- `build.py`: 31 pages, 3 passes, no unresolved reference, no overfull
  box; `sha256sum -c SHA256SUMS`: 23 lines `OK`
- `git status --short`: 14 modified tracked files (`main.tex`, the
  regression test, `MATH_DIFF.md`, the cover letter, `CURRENT_STATUS.md`,
  the three files of this dossier, `SHA256SUMS`, and the five regenerated
  binary files of Paper I); nothing untracked
- complete `git diff` inspected: yes, every text file; of the binary
  files only the digests
- `git diff --check`: exit 0, no output; no lone carriage return in any
  changed text file (byte count)
- protected paths unexpectedly changed: none; the Paper II packages, the
  certificates and the six figures are not in the diff

## Residual uncertainty

- Appendix D has not been read by a human referee.
- The proof of the onset law for every `k` stays outside the paper.
- arXiv's and Editorial Manager's own compilation, the forms behind their
  logins, and the hosted CI runs of the commit were not checked.
- Only the version number, date and title of arXiv:2609.13630v5 were read.
- Run times are wall-clock times on one machine.
- The tag `paper-i-jogo-r3`, which the manuscript prints, does not exist
  until the author creates it.
