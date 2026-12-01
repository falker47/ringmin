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
