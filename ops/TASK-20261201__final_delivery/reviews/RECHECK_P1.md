# RECHECK_P1 — independent re-verification of two parts of Paper I

Date: 2026-12-01. Checkout verified: `scratchpad\wt\p1` at `9c973a8` (read-only; `git status --short` empty before and after).
Manuscript: `paper_assets/journal_p1_jogo/main.tex` + `numbers.tex`.
Interpreter: `python.exe of CPython 3.14.3` (CPython 3.14.3), python-flint 0.9.0, Arb precision set explicitly to 512 bits in every script (256 in the non-rigorous numeric script).
All code in this directory was written from scratch. Nothing from `src/ringmin`, `verify.py`, `verify_global_brackets.py`, `verify_radii_certificate.py` or any other repository checker was imported, adapted or read before the verdicts below; the repository verifiers were only *run* afterwards for comparison (last section).

## Verdict

| Part | Claim | Verdict |
|---|---|---|
| 1 | `R*(n) <= U_n`, n = 8..14 (and control n = 3..7), Theorem 7.1 upper side | **Verified**, exact rational arithmetic, all 47 stored witnesses + 12 general-radii witnesses |
| 2a | `R_2*(n) <= U_n^(2)`, n = 3..14 (Table 5) | **Verified**, exact rational arithmetic, 12 witnesses |
| 2b | `L_n^(2) < R_2*(n)`, n = 3..14 (Table 5) | **Verified** by a from-scratch re-run of the complete exclusion for every n (own Arb-derived integer bounds); n <= 12 additionally by direct enumeration of all `(n-1)!/2` orders |
| 2c | Printed numbers (Table 5, `numbers.tex`) | Table 5 matches the artifacts exactly (24/24 endpoints). `numbers.tex`: C_2 constants match the cited Paper II revision verbatim but their proofs are **not** verified here; one placeholder remains (see Discrepancies) |

No numerical discrepancy was found between manuscript, `numbers.tex` and artifacts.

## Where the data are (location note)

The witness data are **not** under `results/`:

- Original certificate (linear family, 47 witnesses, positions + stereographic parameters, `L`, `U`): `reproducibility/global_brackets/originals/source/ringmin_global_interval_candidate.json` (file SHA-256 `cfb95a83…49db`, equal to `manifest.json`; the SHA-256 of `json.dumps(certificate, sort_keys=True, separators=(",",":"))` reproduces the manuscript's `6f6c15e1…1cc0`; `hashes.log`).
- General-radii certificates (one witness per row, both families): `paper_assets/general_radii/certificates/{linear,quadratic}_NN.json`.
- `results/nNN/optimum.json` only holds the historical float64 solver placements. They are not rational witnesses at `U_n`: under the rigorous angular test they are feasible at `U_n` for n = 3..7 but **not** for n = 8..14 (nor at their own stored `R_float64`, for any n). The manuscript does not use them for Theorem 7.1; their `R_mpmath_30` lies in `(L_n, U_n]` for all n. Reported for completeness.

## Part 1 — upper witnesses, radii 1..n

What Section 6.5 requires: for each radius r a rational stereographic parameter `t_r`, centre `C_r = (U_n+r)((1-t²)/(1+t²), 2t/(1+t²))` (Eq. (14)); exact checks `|C_r|² = (U_n+r)²` and `|C_a-C_b|² > (a+b)²` for every pair a<b; plus a second, angular check of the scaled positions (both directed arcs, padding `ceil(2^128/10^16)`).

Checks performed per witness (`rc_common.py`, `part1_upper_linear.py`):
1. well-formedness: order is a permutation of 1..n, n parameters;
2. **exact rationals** (`fractions.Fraction`): `|C_r|² == (U+r)²` for all r; `|C_a-C_b|² - (a+b)² > 0` for **all** pairs; polar order of the centres (half-plane + cross products) equals the claimed cyclic order, directions distinct; the recorded `minimum_squared_distance_gap` is reproduced exactly;
3. **Arb, angular** on the stored positions `p_i/2^128`: `0 <= p_0 < … < p_{n-1} < 2π`; for all i<j, `θ_U <= p_j-p_i <= 2π-θ_U` with certified strict signs; `Σ adjacent θ_U < 2π`;
4. **Arb, Cartesian** from those angles: `|C_i-C_j| - (r_i+r_j) > 0` for all pairs; `|C_i| - r_i` encloses `U` (width < 3e-152);
5. the same Arb angular/Cartesian checks on the angles `2·atan(t_r)` of the stereographic witness;
6. all 6008 directed inequalities also hold with the recorded padding 34028236692093846346338 (`padding_check.py`).

Command: `python.exe -I part1_upper_linear.py ..\wt\p1 part1_upper_linear.json` (2 s) → `part1_upper_linear.log/.json`.

| n | L_n | U_n | U_n−L_n | Table 4 (L, U, #witnesses) = artifact | witnesses verified | method | min `d−(a+b)` (exact) | min angular slack (Arb) | general-radii witness (`linear_NN.json`) |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.26086956521 | 0.26086956522 | 1/10^11 | Y | 1/1 | exact + interval | 8.70e-17 | 1.0e-16 rad | Y (1.3e-38) |
| 4 | 0.84445358956 | 0.84445358957 | 1/10^11 | Y | 1/1 | exact + interval | 1.75e-16 | 1.0e-16 | Y (2.6e-38) |
| 5 | 1.69549408120 | 1.69549408121 | 1/10^11 | Y | 1/1 | exact + interval | 2.69e-16 | 1.0e-16 | Y (4.0e-38) |
| 6 | 2.79491951889 | 2.79491951890 | 1/10^11 | Y | 1/1 | exact + interval | 3.66e-16 | 1.0e-16 | Y (6.2e-38) |
| 7 | 4.15318955374 | 4.15318955375 | 1/10^11 | Y | 1/1 | exact + interval | 4.70e-16 | 1.0e-16 | Y (7.3e-38) |
| **8** | 5.76779428458 | 5.76779428459 | 1/10^11 | Y | 1/1 | exact + interval | 6.01e-16 | 1.0e-16 | Y (9.9e-38) |
| **9** | 7.72672655261 | 7.72672655262 | 1/10^11 | Y | 1/1 | exact + interval | 7.68e-16 | 1.0e-16 | Y (1.1e-37) |
| **10** | 9.97990738586 | 9.97990738587 | 1/10^11 | Y | 4/4 | exact + interval | 8.65e-16 | 1.0e-16 | Y (1.3e-37) |
| **11** | 12.48872048718 | 12.48872048719 | 1/10^11 | Y | 6/6 | exact + interval | 1.01e-15 | 1.0e-16 | Y (1.6e-37) |
| **12** | 15.25887043044 | 15.25887043045 | 1/10^11 | Y | 9/9 | exact + interval | 1.15e-15 | 1.0e-16 | Y (1.9e-37) |
| **13** | 18.31756304721 | 18.31756304722 | 1/10^11 | Y | 10/10 | exact + interval | 1.28e-15 | 1.0e-16 | Y (1.9e-37) |
| **14** | 21.66539518221 | 21.66539518222 | 1/10^11 | Y | 11/11 | exact + interval | 1.43e-15 | 1.0e-16 | Y (2.7e-37) |

All separations are strict. Totals reproduced: 47 witnesses, 540 central tangencies, 3004 outer pairs, 6008 directed angular inequalities (= manuscript Section 10). The stereographic angles and the stored positions agree to 1.7e-40 rad. Endpoints of `linear_NN.json` equal the original `L_n, U_n` as rationals.

Margins are deliberately tiny: the witnesses are padded by exactly 1e-16 rad (original) or ~1e-38 (general-radii). With the stored directions the witness stays valid only down to `U_n − δ`, δ between 5e-17 and 5e-15 (original) or ~1e-38..1e-36 (general-radii) (`negative_controls.json`, field `R_margin_of_stored_directions`). This does not weaken the result: the test is exact.

Non-rigorous cross-check (`numeric_rfull.py`, Floyd–Warshall bisection on Arb midpoints): `R_full` of every stored witness order lies in `(L_n, U_n]`, e.g. n = 14: 21.6653951822145139, `U−R_full` = 5.5e-12; n = 8: `U−R_full` = 3.9e-13 (smallest). Values agree with the historical `R_mpmath_full` to < 1e-27.

## Part 2 — square radii 1², …, n² (Table 5)

Manuscript claims (Section 9, Appendix C, §1): `L_n^(2) < R_2*(n) <= U_n^(2)`, width exactly 1e-11, n = 3..14, one Cartesian witness per row; lower exclusion by deleting the d smallest radii and lifting each surviving core in all gaps (n = 14: d = 4, ten-disk cores, 10·11·12·13 lifts each); C_2 with `(434+4√2)/(1587π) <= C_2 < 0.088581212993` cited from the revised Paper II.

### (a) Upper bounds
Same checks as Part 1 on `quadratic_NN.json` (exact rational all-pairs + tangency + polar order; Arb angular and Cartesian on `2·atan t`). All 12 verified, strict.

### (b) Lower bounds — re-derived and re-run
Argument re-derived by hand: in a feasible placement, any ≥3 disks in induced cyclic order have directed gaps summing to 2π, each ≥ `θ_R(a,b)` (Lemma 2.1), so `Σθ_R <= 2π` on every induced cycle. With integers `w_ab <= 2^128·θ_L(a,b)` and `T > 2^128·2π`, an induced cycle of weight `> T` (hence `>= T+1`) has true excess `> 2^-128` at `L`; `|∂θ/∂R| = sqrt(ab/(R(R+a+b)))·(1/(R+a)+1/(R+b)) <= 2a_n/L²` (checked) keeps the violation on `[L, L+ε]`, `ε = min((U−L)/2, L²/(4·2^128·n·a_n))`; smaller R only enlarges angles. So complete exclusion at `L` gives `R_2* >= L+ε > L`.

Computation (`part2_square.py`), per n:
- own weights `w = floor(2^128·θ_L)` from Arb balls (unique-integer floor, re-certified `w <= x < w+1`), own `T = floor(2^128·2π)+1 = …566602`;
- the certificate's `angle_lower` and `tau_upper` are **checked** valid: every stored weight equals own floor − 1, `tau_upper` = own T + 1 (both conservative);
- **core run**: brute-force enumeration of all `(k−1)!/2` cyclic orders of the k = n−d largest radii (no pruning, no DP), survivors (weight <= T) lifted by sequential insertion into all gaps, every lift must have an induced cycle (delete the j smallest, j = 0..n−3) of weight > T; identities `P+2K=(k−1)!`, `E=K·I`, `(P/2)·I+E=(n−1)!/2`, lifts pairwise distinct;
- repeated with the certificate's weights/T: `pruned_oriented`, `retained_cores`, `explicit`, `full_classes` equal the stored `coverage` for all 12 rows;
- **direct run** (n <= 12): d = 0, every one of the `(n−1)!/2` full orders tested individually;
- **other depths**: same proof with d−1 and/or d+1;
- strict buffer in the file equals the Appendix C formula (exact rational equality);
- control: the same exclusion at `R = U` must fail and the witness order must survive (it does, every n).

Commands: `python.exe -I part2_square.py ..\wt\p1 part2_square_n03_12.json --nmin 3 --nmax 12 --brute-max 11 --alt-depth --alt-offsets 1,-1 --alt-kmax 11` (28 s); `… part2_square_n13_14.json --nmin 13 --nmax 14 --brute-max 11 --alt-depth --alt-offsets 1 --alt-kmax 11` (8 min); `… part2_square_brute12.json --nmin 12 --nmax 12 --brute-max 12` (2 min).

| n | L^(2) | U^(2) | Table 5 = artifact | upper verified (exact; min `d−(a+b)`) | d, k | cores enumerated | survivors K | explicit lifts E | unexcluded | least certified excess (rad) | counts = certificate | all orders directly (d=0) | other depth(s) | lower verified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.38338703613 | 0.38338703614 | Y | Y (1.9e-38) | 0, 3 | 1 | 0 | 0 | 0 | 3.2e-11 | Y | Y (1) | – | Y |
| 4 | 1.49562841187 | 1.49562841188 | Y | Y (3.8e-38) | 0, 4 | 3 | 0 | 0 | 0 | 7.0e-12 | Y | Y (3) | d=1 Y | Y |
| 5 | 3.93432771714 | 3.93432771715 | Y | Y (7.4e-38) | 1, 4 | 3 | 0 | 0 | 0 | 3.3e-12 | Y | Y (12) | d=0, 2 Y | Y |
| 6 | 8.46793507608 | 8.46793507609 | Y | Y (1.0e-37) | 1, 5 | 12 | 0 | 0 | 0 | 2.8e-12 | Y | Y (60) | d=0, 2 Y | Y |
| 7 | 15.00637525781 | 15.00637525782 | Y | Y (1.4e-37) | 2, 5 | 12 | 4 | 120 | 0 | 1.2e-12 | Y | Y (360) | d=1, 3 Y | Y |
| 8 | 24.81845494656 | 24.81845494657 | Y | Y (1.9e-37) | 2, 6 | 60 | 0 | 0 | 0 | 1.2e-13 | Y | Y (2,520) | d=1, 3 Y | Y |
| 9 | 37.92684891176 | 37.92684891177 | Y | Y (2.6e-37) | 2, 7 | 360 | 0 | 0 | 0 | 7.2e-13 | Y | Y (20,160) | d=1, 3 Y | Y |
| 10 | 54.90598352079 | 54.90598352080 | Y | Y (6.3e-37) | 3, 7 | 360 | 2 | 1,008 | 0 | 4.4e-13 | Y | Y (181,440) | d=2, 4 Y | Y |
| 11 | 76.60997082351 | 76.60997082352 | Y | Y (7.6e-37) | 3, 8 | 2,520 | 0 | 0 | 0 | 4.4e-13 | Y | Y (1,814,400) | d=2, 4 Y | Y |
| 12 | 103.29187664743 | 103.29187664744 | Y | Y (4.5e-37) | 3, 9 | 20,160 | 32 | 31,680 | 0 | 1.8e-13 | Y | Y (19,958,400) | d=2, 4 Y | Y |
| 13 | 135.45085966939 | 135.45085966940 | Y | Y (5.1e-37) | 4, 9 | 20,160 | 3 | 35,640 | 0 | 1.2e-13 | Y | not run (239,500,800 orders, est. 25 min) | d=3 Y (K=1,237, E=1,632,840) | Y |
| 14 | 173.72227944147 | 173.72227944148 | Y | Y (5.9e-37) | 4, 10 | 181,440 | 17 | 291,720 | 0 | 8.3e-14 | Y | not run (3,113,510,400 orders, est. 5–6 h pure Python) | d=3 Y (K=34,321, E=58,894,836) | Y |

Search sizes are small enough that nothing had to be taken from the certificate: for n = 13, 14 the proof rests on two independent complete deletion/lift runs (d = 4 and d = 3), not on direct enumeration. Text claims confirmed: n = 14 uses d = 4, 17 surviving ten-disk cores, 17,160 lifts each, 291,720 explicit orders, 3,113,510,400 classes.
Numeric cross-check: `R_full(witness order)` ∈ `(L, U]` for all 12 rows (`numeric_rfull.log`).

### (c) Printed numbers
- Table 5 (`main.tex` 576–587): all 24 endpoints equal `lower`/`upper` of `quadratic_NN.json` as exact rationals; width exactly 1e-11; one witness per row. Same for `paper_assets/general_radii/quadratic_brackets.tex` and the README table.
- `numbers.tex`: `\CtwoLower = (434+4\sqrt{2})/(1587\pi)` ≈ 0.0881834425, `\CtwoUpper = 0.088581212993`, `\CstarLower/Upper = 0.1405694688 / 0.140958576058`: identical to the text of the cited revision (`git show 6157a64:paper_assets/journal_p2_sidma/main.tex`, lines 26, 30, 163, and its `numbers.tex`); lower < upper, gap 3.98e-4 as `MATH_DIFF.md` says. The finite ratios `R_2*(n)/n³` (0.0142 … 0.0633 at n = 14) do not contradict the limit bounds. The proofs of these constants live in Paper II and were not checked.

## Negative controls (`negative_controls.py`, 25 s; all 71 witnesses of both families)

| Mutation | Rejected / total |
|---|---|
| central radius `R = L` (exact Cartesian / Arb angular) | 71/71, 47/47 |
| `R = L − (U−L)` | 71/71, 47/47 |
| `R = U − (U−L)/10` | 71/71, 47/47 |
| swap the two largest radii | 71/71 |
| swap any two circles (all pairs; exact Cartesian) | 3910/3912 |
| swap any two circles (Arb angular, original certificate) | 3004/3004 |
| one parameter replaced by another's (`t_1 := t_2`) | 71/71 |
| one position shifted by 1e-3 rad | 493/493 |
| last position pushed beyond 2π | 47/47 |
| `t_i` scaled by 1.001 (each i) | 626/673 |
| leading digit of `t_1` changed | 65/71 |
| duplicate radius / foreign radius / missing disk / missing parameter / wrong radius family | 71/71 each |
| lower-bound exclusion run at `R = U` (must not complete) | fails as required, 12/12; witness order survives |
| lexicographic misreading of `angle_lower` (accidental, during development) | rejected as invalid lower bound for n = 4..10 (log of that first attempt was overwritten by the corrected quick run) |

The accepted mutations are genuine: swap of radii 1 and 4 in square n = 10, 11, and moves of a small disk inside its pocket (smallest disks have room). A plain float64 recomputation shows the minimum pair margin is unchanged by them (`negative_controls_float_crosscheck.log`).

## Discrepancies and notes (exact locations)

1. `numbers.tex` line 6: `\GeneralRadiiCommit` is still the placeholder `[commit after merge]`; it is printed at `main.tex` line 626, while the hyperlink at line 624 pins `d93fca9…`. `numbers.tex` line 1 carries the comment "requires the revised Paper II on arXiv before submission".
2. Witness data location: not in `results/` (see above). `results/nNN/optimum.json` placements for n >= 8 are not feasible at `U_n` under a rigorous test; harmless for the manuscript, which relies on the rational witnesses.
3. Thresholds: Appendix B prints `T_+ = …566602` (confirmed: least integer above 2^128·2π). The 24 general-radii certificates store `tau_upper = …566603` and weights one unit below the floor. Valid and consistent with Appendix C ("`2π < T/S`"), just not the same integer as Appendix B.
4. Section 6.5 says a parameter `t_r` "for every radius r"; in the files the parameters are listed by position in `order`, not by radius. Cosmetic.
5. Table 4 prints `1.69549408120`, `2.79491951890`; the certificate strings are `1.6954940812`, `2.7949195189`. Equal rationals.

No discrepancy in any endpoint, count or hash.

## Proved here vs. still trusted

Proved by these computations (given the items below): `R*(n) <= U_n` for n = 3..14; `R_2*(n) <= U_n^(2)` and `R_2*(n) >= L_n^(2)+ε > L_n^(2)` for n = 3..14; equality of all printed endpoints with the artifacts.

Still trusted / not verified:
- correctness of FLINT/Arb (sqrt, asin, atan, sin/cos, π), CPython integers/`Fraction`/`itertools`, hardware; the exact upper-bound checks depend only on Python rational arithmetic;
- Lemma 2.1 and the induced-cycle/derivative arguments were re-derived by hand, not machine-checked;
- **linear lower bounds** `L_n < R*(n)` (Theorem 7.1 lower side) were out of scope and not re-run with my code;
- C_2 and C_* bounds (Paper II): only matched against the cited text;
- direct `(n−1)!/2` enumeration for square n = 13, 14 not run;
- nothing here says where `R*` sits inside a bracket, nor anything about optimal orders or floating circles.

## Comparison with the repository verifiers (run after the verdict, not part of the proof)

`python -I -S -B paper_assets/general_radii/verify_radii_certificate.py --all`: 24 × PASS (7.6 s). `python -I -S -B verify_global_brackets.py`: `PASS_GLOBAL_BRACKETS`, 47 witnesses, 540 tangencies, 3004 pairs, 6008 angular inequalities — same counts as mine (`repo_verifiers_comparison.log`).

## Files in this directory

Scripts: `rc_common.py`, `part1_upper_linear.py`, `part2_square.py`, `negative_controls.py`, `padding_check.py`, `numeric_rfull.py`, `make_tables.py`.
Logs/results: `part1_upper_linear.{log,json}`, `part2_square_n03_12.{log,json}`, `part2_square_n13_14.{log,json}`, `part2_square_brute12.{log,json}`, `part2_square_quick.{log,json}` (first trial, n <= 10), `part2_square_run1_stopped.log` (first full run, stopped by me: the d+1 depth for n = 14 was too slow; superseded), `negative_controls.{log,json}`, `negative_controls_float_crosscheck.log`, `padding_check.log`, `numeric_rfull.{log,json}`, `hashes.log`, `tables.md`, `repo_verifiers_comparison.log`. `part2_square_brute13.log` is an aborted run (stopped for memory; no result used).
