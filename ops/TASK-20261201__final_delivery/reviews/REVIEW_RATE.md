# Independent referee report: explicit rate for quantile templates

Reviewed: `NOTE_QUANTILE_RATE.md` and `rate_theorem_section.tex`
(`wt/r25/research/fable_sprint_2026-11`, commit `ea59847`) against the SIDMA
draft `wt/p2/paper_assets/journal_p2_sidma` (checkout `b999f9f`; `main.tex`,
`sections/*`, `shared.tex`, `numbers.tex` are identical to the note's target
commit `51dfc1b`, only the supplement differs).
Date: 2026-12-01. Everything below was checked with code written from scratch
in this directory. The sprint's own `rate/`, `logs/`, `controls/` were not
opened before the verdicts in Section 1 were written (see Section 8).

## 1. Verdicts

| # | Item | Verdict | Reason |
|---|------|---------|--------|
| 1 | Theorem 1 (two-parameter bound (1.1)-(1.2)) and the rate `-M <= b_n^Q - nE <= (5/2) M sqrt(n log2 n)` | **ACCEPT** | Every step of Section 3 re-derived; (F1)-(F5) are in the manuscript with the hypotheses used; Lemma 3 and its `(k-1) rho` count are correct; no counterexample in exact tests. |
| 2 | Corollary 2 and the split of ranges | **ACCEPT** | Threshold re-derived: the written argument gives `< 2.4326 sqrt(n log2 n)` for `n >= 2^11` (it fails at `2^10`); finite range `2 <= n < 2^11` re-verified by an exact integer test. |
| 3 | Corollaries 3-5 (ring radius, power radii, arbitrary arrays) | **ACCEPT** | Normalisations, powers of `n` and constants are right and independent of `p`; consecutive-radii inequality holds with certified margins for `3 <= n <= 14`. |
| 4 | `rate_theorem_section.tex` versus the note and the manuscript | **ACCEPT-WITH-REQUIRED-CHANGES** | States exactly what the note proves, compiles in the draft with no undefined or duplicate label; four small corrections needed before inclusion (Section 6). |

No mathematical error was found. All required changes are editorial or
concern the reproducibility pointer of the finite computation.

## 2. Item 1: Theorem 1

### 2.1 Definitions and quantifiers

- `b(a)`: `def:line` (law.tex 22-29). `b_n^Q` and the domain "nondecreasing
  `Q:(0,1]->[0,M]`": law.tex 90-91. Same as the note.
- `E`: limit in `lem:profile-copy`; it equals `inf_{n>=2}(b_n^Q+M)/n` for
  every admissible `M` (the term `M/n` vanishes), so `E` does not depend on
  the bound `M` chosen. The theorem is therefore valid for any `M >= sup Q`.
- The theorem is about a general nondecreasing `Q`, not only quantile
  functions `Q_mu` (which are left-continuous). This is what
  `lem:profile-copy` covers too.

### 2.2 Imported facts

| Fact | Where | Form used = form proved? |
|------|-------|--------------------------|
| (F1) deletion/decrease monotone, order-free | law.tex 49-50 | Yes. Immediate from `def:line`. Tested exactly (script C6). |
| (F2) gap `M` joins two placements | `lem:closing`, law.tex 55-56, 62-63 | Yes; with several copies in a row, non-adjacent copies are farther apart. |
| (F3) `lim = inf_{n>=2}(b_n^Q+M)/n` | `lem:profile-copy` | Yes. I re-checked `m(i+d)-nqi = d(m-i) >= 0` and the limsup/liminf step. Finite inequality tested exactly on 288 cases (C2). |
| (F4) ring/line squeeze, `n >= 3` | `lem:profile-squeeze` | Yes. Both directions re-derived from (2.1) of the draft (`asin z >= z`, `atan z <= z`). Tested against the certified `R*(n)`, `3 <= n <= 10` (script D). |
| (F5) Lipschitz bound | `eq:profile-change`, inside the proof of `thm:profile-law` | Yes. Stated and proved in three sentences there; the path argument is correct. 400 exact random tests (C6). |

Remark: (F5) is stated inside a proof, not as a numbered lemma. This is
enough for a citation by equation number.

### 2.3 Proof steps (note Section 3)

- **Lower bound.** `(b_n^Q+M)/n >= E` is (F3). Correct. Attained by `Q = M`.
- **3.1** `b(U_q) <= b_{kq}^Q + qM`. For `(j-1)q < i <= jq`,
  `(j-1)/k < i/(kq)`, so `Lambda_q <= grid` termwise; `U_q` is `Lambda_q`
  minus `q` zeros plus `q` marks `v_k`; appended points are `>= M` from
  everything. Correct, including `k = 1`. Exact brute force: 144 cases (C3).
- **3.2** (i)-(iii) are immediate. Correct.
- **3.3 Lemma 3.** Checked line by line:
  - support reduction: all blocks of `F_l` have `r 2^-l` points, so a
    dependency `z` has `sum z_B = 0` and both signs; moving along it keeps
    the combination and the total weight, does not raise the cost and
    removes a block. Correct.
  - one level: `H_l = |d^(l)|/(r 2^-l)` is an integer, hence so is `Phi_l`;
    `Phi_l <` (support size) `<= k`, so `Phi_l <= k-1` (also when the
    support is empty). `d^(l+1) = sum f_B c(B)` is a nonnegative integer
    vector with sum `r 2^-l Phi_l`. Splitting gives total weight `2 Phi_l`
    and (3.3) by (ii). Correct.
  - last level: independent unit vectors, so one block per type and integer
    weights; `Phi_rho = 0`. Correct.
  - count: `sum_l (H_l - Phi_l) = H_0 + sum_{l<rho} Phi_l - Phi_rho
    <= |d|/r + (k-1) rho`. I recomputed the telescoping; the term is
    `(k-1) rho`, not `2(k-1) rho`. Correct. The per-level bounds
    `<= |d|/r` and `<= 2(k-1)` are also correct.
- **3.4** `d = (Tr/k) 1` is an integer vector (`k | r`) with sum `Tr`;
  `g = Tr/(kq)` represents it by (iii). At most `T + (k-1) rho` copies,
  hence at most `T + (k-1) rho - 1` gaps. (3.4) is correct.
- **3.5** `b(V_T)` does not depend on `q`; the limit along multiples of
  `r/k` uses (F3). Correct.
- **3.6** `j(i) = ceil(ik/n)`, `Q(i/n) <= v_{j(i)}`, each type used
  `floor(jn/k) - floor((j-1)n/k) <= ceil(n/k) <= Tr/k` times. Correct.
  `n <= Tr <= n + r - 1` and (1.2): correct (exact check on 54,444 triples,
  A1).

Edge cases examined: `M = 0` (all terms vanish; the note assumes `M > 0`,
which loses nothing); constant `Q`; `Q` with jumps and with zeros; coinciding
marks of different types; `n < k`; `kappa = rho = 0`; `n` not a power of two
(only `T` depends on `n`). None breaks a step.

### 2.4 Scripts

`b_rounding_lemma.py` executes the proof of Lemma 3 as an algorithm in exact
rationals and asserts each intermediate claim (integrality of `H_l`, `Phi_l`;
`Phi_l <= k-1`; `H_{l+1} = 2 Phi_l`; (3.3); integrality at the last level;
(a), (b), (c)), then builds the placement of `V_T` and checks all pairs and
(3.4).

```text
python -I b_rounding_lemma.py
instances: 4160  (mode thm: 2080, mode gen: 2080), support reductions performed: 9617
largest observed (pieces - |d|/r) / ((k-1) rho): 1 = 1.0000
ALL PASS: every asserted step of Lemma 3 and inequality (3.4) held exactly on all instances
```

`k <= 8`, `r <= 32`, up to 192 points, random/sorted/clustered words, ties,
zero marks, slack placements; mode `gen` uses non-constant weights `g`. The
count bound `(k-1) rho` is attained on some instances, so it cannot be
improved inside this lemma without a new idea.

`c_bruteforce.py` computes `b` exactly (branch and bound over all orders,
integer weights) and tests the chain on small instances.

```text
python -I c_bruteforce.py
PASS C1 Section 7 examples for 2<=n<=16 (exact brute force): ex1 b_n - n/8 = 1/4 (n even), 1/8 (n odd); ex2 b_n - n/16 = 1/8; atom b_n = n-1
PASS C2 lem:profile-copy finite inequality b_m <= ceil(m/n)(b_n+M)-M, 288 cases, exact
PASS C3 step 3.1: b(Lambda_q) <= b_kq^Q and b(U_q) <= b_kq^Q + qM, 144 cases, exact; least slack 1
PASS C4a inequality (3.4) with P minimal: b(V_T) <= (Tr/(kq)) b(U_q) + (T+(k-1)rho-1)M, 3885 cases, exact; least slack 0
PASS C4b step 3.6: b_n^Q <= b(V_T), 998 cases, exact
PASS C5 (1.1) both sides on ex1, ex2, atom for 2<=n<=3000 and all kappa<=rho<=13 (944685 cases, exact); least slack upper side 7/4, lower side 0
PASS C6 (F5) |b(a)-b(c)| <= 2 sqrt(M) sum|sqrt a_i - sqrt c_i| and (F1) monotonicity, 400 random exact cases
PASS C7a note Section 7 observation b_n - nE < -0.17 for the uniform law, 2<=n<=10 (rigorous given the imported bound E > pi*0.1405694688)
PASS C7b lower side b_n - nE >= -1 for the uniform law, 2<=n<=10 (given the imported bound E < pi*0.140958576058)
```

Templates: `t^2`, `t^4`, a three-step function, the two examples of
Section 7, a template vanishing on half the interval, one atom, a two-atom
quantile. (3.4) is attained with equality in some cases (least slack 0).

**What these scripts prove and do not prove.** They prove the stated
inequalities on the listed finite instances and nothing else. They cannot
confirm the upper bound of (1.3) in any informative way: for `n <= 33` it
is weaker than `b_n <= (n-1)M`, and for the templates where `E` is known
exactly `b_n - nE <= M/4`. A counterexample to (1.3) would need
`b_n^Q - nE` of order `sqrt(n log n)`, and none of the examples I could
solve exactly comes near it. The verdict on Theorem 1 rests on the proof,
which I checked in full; the scripts check that I read each step correctly.

Classification: **exact theorem** ((1.1), (1.2), and (1.3) for `n >= 2^11`
and for `n <= 33`).

## 3. Item 2: Corollary 2

### 3.1 Threshold

With `L = log2 n`, `rho = ceil(L/2)`, `k` the power of two in
`(c/sqrt2, c sqrt2]`, `c = sqrt(2n/(L+2))`, I re-derived
`sqrt n <= r < 2 sqrt n`, `2 rho < L+2`, `k < sqrt n` (needs `L > 2`),
`r + n/r <= (5/2) sqrt n`, `n/k + k rho < (3/2) sqrt(n(L+2))`,
`r/k < 2 sqrt(L+2)`, and

```text
B / sqrt(nL) < f(L) = (3/2) sqrt(1+2/L) + (5/2)/sqrt(L) + 2 sqrt(1+2/L) 2^(-L/2),
```

with every term decreasing in `L > 0`. Rational bounds give
`f(11) < 2.43266 < 5/2` and `f(10) > 2.50211 > 5/2` (Arb:
`f(11) = 2.432494...`, `f(10) = 2.502202...`). So the written argument is
valid for `n >= 2^11` and does not work at `n = 2^10`. Floating-point
exploration only: `f = 5/2` near `L = 10.0285` (`n ~ 1044`), so `2^11` is a
convenient, not a minimal, threshold.

I also evaluated the recipe directly: for 44,863 values of `n >= 2^11` (all
`n` in `[2^11, 2^15]`, a sample up to `2^17`, and `2^j`, `2^j +- 1` up to
`2^40`, `10^j` up to `10^12`) every sub-inequality and
`B < (5/2) sqrt(n log2 n)` hold, certified with Arb at 200 bits (exact
rationals at powers of two).

### 3.2 Finite range

`B(n,kappa,rho) = Tr + Tr/k + T + (k-1) rho - 1 - n` is an integer, and
`B <= (5/2) sqrt(n log2 n)` is equivalent to the integer inequality
`2^(4B^2) <= n^(25n)`. My script decides this exactly, with no logarithm:

```text
python -I a_cor2_threshold_finite.py
PASS A1 identities for (1.2),(4.1) on 54444 parameter triples (exact rationals)
PASS A2d f(11) < 5/2 (rational bounds)
PASS A2g f(10) > 5/2 (rational bounds): the written argument does need a threshold above 2^10
PASS A2h Arb: f(11) < 5/2
PASS A3 for every 2 <= n < 2^11: min B(n,kappa,rho) <= (5/2) sqrt(n log2 n) (exact integer test n^(25n) >= 2^(4B^2)); failures=[]
    largest B/sqrt(n log2 n) on [2,2^11):  [(2.293, 3, (5, 0, 0)), (2.1627, 13, (15, 1, 1)), (2.1593, 17, (18, 2, 2)), (2.1228, 65, (42, 2, 2)), (2.1182, 81, (48, 2, 3))]
PASS A4 (n-1) <= (5/2)sqrt(n log2 n) holds exactly for n in [2,33] and for no other n<=4096
PASS A5 note's recipe ... for 44863 values of n >= 2^11 (Arb certified); bad=[]
PASS A6a E_UP > pi * 0.140958576058 (Arb)
PASS A6b all 11 rows of the Section 5.1 table reproduced: (k,r,T), Delta_1 exact; note's ratio is a valid upper bound within 2e-3; last column an upper bound tight to 1e-9
PASS A7 note's two descriptive claims (5.3333 at n=3; <= 2.163 at n=13)
ALL PASS
```

(The first run, kept as `a_cor2_threshold_finite.run1.log`, reported two
failures that were defects of my own test, not of the note: a strict
comparison at the boundary case `n = 2^14`, where `k = c sqrt2` exactly, and
a tolerance that required the note's "ratio" column to be tight to `1e-4`
although the note only claims an upper bound.)

**What the finite computation proves.** For each integer `2 <= n <= 2047`
there is a pair `kappa <= rho` with `B(n,kappa,rho) <= (5/2) sqrt(n log2 n)`.
**What it relies on.** Theorem 1 (inequality (1.1)), `E <= M` and `Tr >= n`,
which turn (1.1) into `b_n^Q - nE <= M B`. It is a finite arithmetic
evaluation of an explicit formula; no search over placements or orders is
involved, and a reader can check any single `n` by hand. For `n <= 33` it is
not needed at all (trivial bound, A4), so the computer-assisted range is
really `34 <= n <= 2047`.

Classification: **exact theorem** for `n >= 2^11` and `n <= 33`;
**computer-certified finite result** (independently reproduced here) for
`34 <= n < 2^11`.

Descriptive claims of Section 5.1 (not part of the theorem): the eleven
`(k,r,T)` and `Delta_1` values are exact; the "ratio" column is a valid
upper bound but up to `1.3e-3` above the true ratio (e.g. `1.9403` versus
`1.93982` at `n = 100`), because it uses a coarse rational `L' <= log2 n`;
the same explains `5.3333` at `n = 3` (true value `25/(3 log2 3) = 5.2577`).
The note says "upper bound" and "`L'`", so nothing is wrong; it could be
made tighter.

## 4. Item 3: Corollaries 3-5

- **Corollary 3.** From (F4) and (1.3):
  `R_n/(N_n n) >= (nE-M)/(pi n) - M/n = E/pi - (1+1/pi) M/n` and
  `R_n/(N_n n) <= (nE + (5/2) M sqrt(n log2 n) + M)/(pi n)`. Correct.
- **Corollary 4.** `Q(t) = t^p` is the quantile function of `U^p`, `M = 1`,
  `N_n = n^p` gives radii `i^p`; multiplying (1.4) by `n^(p+1)` gives (1.5)
  with constants free of `p`. `C_p = E(law(U^p))/pi` is the definition in
  `cor:profile-powers`; `C_1 = C_*` by `thm:existence`. Hence
  `R_p^*(n) = C_p n^(p+1) + O(n^(p+1/2) sqrt(log n))`, with error `O(n^p)`
  on the lower side. Correct.
- **Corollary 5.** (F5) on sorted marks versus `Q_mu(i/n)` gives
  `|b(a) - b_n^{Q_mu}| <= 2 sqrt(M) n W_n`; (1.3) and
  `M/n <= (5/2) M sqrt(log2(n)/n)` (true for `n >= 2`) give (1.6); (F4)
  gives (1.7). Correct.
- **Section 5.3** (bracket for `n >= 3200` from imported certificates):
  re-derived; correct. It uses `prop:lower` and `prop:cert-upper`, which I
  did not re-verify.

Sanity test for consecutive radii (`d_ring_sanity.py`, Arb 200 bits,
worst-case endpoint of `0.1405694688 < C_* < 0.140958576058`, certified
brackets of width `1e-11` from
`reproducibility/global_brackets/.../ringmin_global_interval_candidate.json`,
each containing the value of `results/highprec.csv`):

```text
python -I d_ring_sanity.py ../wt/p2
 n   lower margin   upper margin   (R*-C n^2)/n in
 3     2.947172       7.164914   [-0.33592, -0.33475]
 4     3.862356      11.681061   [-0.35272, -0.35116]
 5     4.763079      16.967477   [-0.36569, -0.36375]
 6     5.630270      22.979176   [-0.37993, -0.37760]
 7     6.474389      29.656566   [-0.39340, -0.39067]
 8     7.292925      36.963003   [-0.40669, -0.40358]
 9     8.173871      44.778325   [-0.41010, -0.40660]
10     9.067149      53.125545   [-0.41160, -0.40770]
11     9.934142      62.020074   [-0.41521, -0.41093]
12    10.780554      71.436010   [-0.41993, -0.41526]
13    11.633592      81.328346   [-0.42342, -0.41836]
14    12.493853      91.680631   [-0.42589, -0.42044]
Corollary 4 (p=1), 3<=n<=14: PASS (all margins certified positive)
(F4) for consecutive radii, 3<=n<=10: PASS
```

"Lower margin" is `R*(n) - C_U n^2 + (1+1/pi) n`, "upper margin" is
`((5/2) sqrt(n log2 n) + 1) n/pi - (R*(n) - C_L n^2)`. Both are positive
for every `n`. In this range `R*(n) - C_* n^2` is about `-0.34 n` to
`-0.43 n`, against the allowed `-1.318 n`: the test is consistent but, as
the note itself says, it cannot discriminate on the upper side (the upper
bound is positive and the data are negative).

Classification: **proved corollaries** of Theorem 1/Corollary 2 and of the
imported (F4), (F5), `cor:profile-powers`; they inherit the
computer-checked range `34 <= n < 2^11`. The table of margins is an
**independently reproduced finite check** of imported certified data.

## 5. Item 4: `rate_theorem_section.tex`

Statement by statement:

| tex | note | Same? |
|-----|------|-------|
| `thm:rate`, (5.1) | Corollary 2, (1.3) | Yes: same domain, `n >= 2`, constant `5/2`, `log2`. |
| `thm:rate`, (5.2), `T = ceil(ceil(n/k) k/r)` | Theorem 1, (1.1) | Yes (same `T`). |
| `cor:rate-ring`, first display | Corollary 3, (1.4) | Yes. |
| power radii display | Corollary 4, (1.5) | Yes; `n >= 3`, every fixed `p > 0`. |
| arbitrary list display | Corollary 5, (1.6) | Yes; (1.7) is omitted, not strengthened. |
| `lem:rate-types`, `lem:rate-rounding` | 3.1, Lemma 3 (a), (b), total of (c) | Yes; the per-level counts are dropped (not needed). |
| remark | Section 7, first item | Yes, shortened. |

No statement is stronger than what the note proves.

Compilation: I copied the draft into `texbuild/`, added the section as
`sections/rate.tex`, and built `main.tex` (pdflatex, bibtex, pdflatex x2)
with the section after `sections/law` and, separately, after
`sections/words`. Both builds end with exit code 0, no undefined reference,
no multiply-defined label, no overfull box; all nine new labels resolve and
all six imported labels (`lem:closing`, `lem:profile-copy`,
`eq:profile-squeeze`, `eq:profile-change`, `thm:profile-law`,
`cor:profile-powers`) exist in the draft. Macros `\Rstar`, `\CC` and the
`remark` environment are defined in `main.tex`/`shared.tex`. The main PDF
grows from 10 to 12-13 pages. Logs: `texbuild/main_after_law.log`,
`texbuild/main_after_words.log`.

## 6. Errors, gaps, ambiguities and required changes

None of these affects the truth of a statement.

**Required before inclusion in the manuscript**

1. *Finite computation has no reproducible pointer*
   (`rate_theorem_section.tex` lines 143-146). "Was evaluated in exact
   integer arithmetic" must name the script and its location in the archive
   and be listed under "Data and code availability". Proposed text: "For
   `34 <= n < 2^11` the minimum of `Tr(1+1/k)+T+(k-1) rho-1-n` over
   `0 <= kappa <= rho <= 13` is at most `(5/2) sqrt(n log2 n)`; this is the
   integer inequality `2^(4B^2) <= n^(25n)`, checked by `<script>`. For
   `n <= 33` use `b_n^Q <= (n-1)M`." This also removes the minimum over an
   infinite set of pairs and shortens the computer-assisted range.
2. *Placement and forward reference* (header comment, lines 1-6, and
   Corollary `cor:rate-ring`). The file says it "could be `\input` after
   `sections/law.tex`", but the corollary uses `R_p^*(n)`, `C_p` and
   `cor:profile-powers`, which are defined in `sections/words.tex`. Insert
   the section after `sections/words` (compiles, checked), or keep it after
   `law` and move the power-radii sentence behind `cor:profile-powers`.
3. *Statements of the draft that become false or stale* (`main.tex`
   lines 251-252 "Even for the quantile grid, the passage ... uses the limit
   in Lemma lem:profile-copy" in a paragraph saying no rate is prescribed;
   line 268-270 "subleading terms remain open"; `thm:existence` gives only
   `o(n^2)`). They must be reworded when the section is added, e.g. "for
   the quantile grid Theorem `thm:rate` gives the rate
   `O(M sqrt(log n / n))`" and "the true order of the subleading term
   remains open". The note (Section 8) already says this is not applied.
4. *Strict inequality when `M = 0`* (tex line 137-138, "exceeds `nE` by
   less than `M(...)`"). The theorem allows `M = 0`, where `0 < 0` is false.
   Write "by at most" or add "we may assume `M > 0`".

**Recommended**

5. Tex line 142-143: "whose sum is below `2.44 sqrt(nL)`" needs the
   sentence that makes it true for all `L >= 11`: "after division by
   `sqrt(nL)` each of the three bounds decreases in `L`, and at `L = 11`
   their sum is `2.4325`".
6. Tex remark (lines 158-159) and note Section 7: the example `Q = 0` on
   `(0,1/2)`, `M/4` on `[1/2,1)`, `Q(1) = M` is not left-continuous at `1/2`
   and at `1`, so it is not the quantile function of any law. The claim is
   true for the theorem as stated (general nondecreasing `Q`), but a reader
   will take it as a statement about laws. Say so, or use the genuine law of
   the note, `0.999 delta_{0.05} + 0.001 delta_1`: there
   `b_n = 0.05(n-2) + sqrt(0.05)` for `2 <= n <= 1000` and
   `E <= 0.0503472` (one large mark every 1000, isolated), so
   `b_n - nE > 0` for `2 <= n <= 355` (my hand computation; exact theorem,
   not computer-checked).
7. Notation clashes inside the draft: `B` is the closing circumference
   `B(a)` in `lem:closing` and a block in the new section; `U_q` next to
   the uniform variable `U`; `d`, `q` reuse the letters of the proof of
   `lem:profile-copy`. Rename blocks (e.g. `J`) and the lists (e.g.
   `\mathcal U_q`, `\mathcal V_T`).
8. `lem:rate-types` proof (tex lines 63-66) stops before the conclusion;
   add "the span grows by at most `qM` (it is `(q-1)M` if `k = 1`)".
   Proof of `thm:rate`, line 118: add "an integer vector since `k | r`".
9. Note, domain line: `M > 0` is assumed; the statements also hold for
   `M = 0` (trivially). Note Section 5.1: the "ratio" column and the value
   `5.3333` use a coarse `L'`; true values are `1.9398`, ..., and `5.2577`.
10. (F5) is cited as an equation inside the proof of `thm:profile-law`.
    Promoting it to a numbered lemma would make the dependence of the last
    assertion of `cor:rate-ring` cleaner.

## 7. Not verified

- `prop:cert-upper` and `prop:lower` (the enclosure of `C_*` and the bound
  for `C_2`), and the certified brackets for `R*(n)`, `3 <= n <= 14`: used
  as imported data in script D, in C7 and in Sections 5.2-5.3 of the note.
- `cor:profile-powers` beyond the identification `C_p = E(law(U^p))/pi`
  that Corollary 4 needs, and `thm:profile-law` itself (not used by
  Theorem 1; only its internal estimate (F5) is).
- The note's statement that a separate agent ran about 2,900 instances.
- Whether `sup_n (b_n^Q - nE)` is finite, and any sharpness of the exponent
  or of `5/2`: open, as the note says. *Numerical observation* (mine): on
  `2 <= n < 2^16` the optimised two-parameter bound is at most
  `2.293 sqrt(n log2 n)` (at `n = 3`), `2.163` for `n >= 4`.
- SIAM page limits and style after the insertion.

## 8. Comparison with the sprint's own material

Done last, after Sections 1-7 were written. I read the sprint's
`logs/rate_bound_verify.log`, `logs/rounding_verify.log`, the file list of
`rate/` and the function names of `rate/rate_bound_verify.py`. I did not run
or adapt any of that code, and did not open `controls/` or the JSON
certificates.

- Their R3 (`2 <= n <= 32768`, `min B <= (5/2) sqrt(n log2 n)`) agrees with
  my A3/A7. Their test uses the rational lower bound
  `log2 n >= (bitlength(n^16) - 1)/16`, which is sound but coarse; this is
  the source of `5.3333` at `n = 3`. Mine is the exact integer equivalence
  `2^(4B^2) <= n^(25n)` on `[2, 2^11)` and Arb beyond.
- Their R4 (`2.432494 < 5/2` at `L = 11`) agrees with my A2.
- Their R2 (table) agrees with my A6 for the eleven rows printed in the
  note.
- Their rounding check covers 18 certificate instances with `k <= 32`,
  `r <= 64`; mine covers 4,160 generated instances with `k <= 8`, `r <= 32`
  and asserts the intermediate claims of the proof as well. No disagreement.
- The note's remark that the optimised bound does not beat `n - 1` for
  several `n <= 21`: confirmed by my own formula, exactly for
  `n in {2,...,11, 13, 14, 17, 18, 21}`.

## 9. Files in this directory

| File | Content |
|------|---------|
| `a_cor2_threshold_finite.py`, `.log`, `.run1.log` | Corollary 2: threshold, finite range, table |
| `b_rounding_lemma.py`, `.log` | Lemma 3 and (3.4) as an exact algorithm |
| `c_bruteforce.py`, `.log`, `uniform_b_enclosures.json` | exact brute force of `b`; steps 3.1, 3.4, 3.6; examples |
| `d_ring_sanity.py`, `.log` | Corollary 4 and (F4) against certified `R*(n)` |
| `texbuild/` | scratch copy of the draft with the new section, two builds |

Interpreter: `python.exe of CPython 3.14.3`
(3.14.3), python-flint 0.9.0 with `flint.ctx.prec = 200` set in scripts A
and D; scripts B and C use the standard library only.
