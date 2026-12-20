# A second-neighbour lower bound for the constant C_*

```text
run_on=2026-12-18
base=main @ 4e02eb5
mode=STRICT (mathematical claim and certificate)
state=merged into main at 190436f (2026-12-20); author-internal; adversarial review of 2026-12-20 (Section 8); no review under RINGMIN_REVIEW_PROTOCOL.md
scope=new files under research/fable_cstar_2026-12/ only
status_updated=2026-12-20 (this header, the paragraph "Status on 2026-12-20" and Section 8; proofs, certificate, verifier and logs unchanged)
```

No manuscript, submitted package, tag, ledger, status file or roadmap was
changed. Both papers are under review; nothing here enters them. The task
asked for new files under this directory only, so the dossier of `AGENTS.md`
Section 6 is folded into this note; promoting the result to a ledger is a
separate reviewed task.

Status on 2026-12-20. The paragraph above describes the run of 2026-12-18.
This folder is on `main` since `190436f`, as committed at `7803f90`. Both
endpoints of Section 0 are superseded by
`research/cstar_bracket_2026-12/NOTE.md` (below: the *later note*): the
lower one by its Corollary L, the same theorem with a finer certificate,
and the upper one by its Section 2.3. The ledger entry is "Second-neighbour and
cyclic-word certificates: narrower endpoints (December 2026 notes)" of
`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`; the task that wrote it is
`ops/TASK-20261220__cstar_bracket_integration/`. Section 8 records the
adversarial review of 2026-12-20 and what it does not cover.

## 0. Result

```text
before   0.1405694688   < C_* < 0.140958576058     width 3.891e-4
after    0.140839831359 <= C_* < 0.140958576058    width 1.187e-4
```

The new lower endpoint is `0.140839831359`. It exceeds the previous one,
`C_term + eta_width`, by `2.7036e-4`; the target of the task was `1e-5`.
The upper endpoint is unchanged.

| Claim | Class |
|---|---|
| Propositions 1 to 3, Lemma 4, Theorem 5, Lemma 6, Remark 7 | exact theorems, author-internal |
| Inequality (D) for the stored pair `(phi, h)` on all `128^3` cells | computer-certified finite result (exact integers) |
| `C_* >= 0.140839831359` | proved corollary of Theorem 5, of the certified check and of the limit theorem of `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md` |
| Float LP values of Section 6, the estimate of `C_*`, the cyclic closure | numerical observations, heuristic |

## 1. The envelope form of the fixed-order recursion

Notation as in `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md`: marks
`a_i` in `[0,1]`, constraint `|x_i - x_j| >= sqrt(a_i a_j)`, fixed-order
span `ell(w)` given by recursion (2) there, `b_n` the least span of the marks
`i/n`, `E = lim b_n/n`, `C_* = E/pi`.

Write `s_i = sqrt(a_i)` (the *sign*), so that the constraint is
`|x_i - x_j| >= s_i s_j`.

**Proposition 1.** For a word `w = (s_1, ..., s_N)` define functions on
`[0,1]` by `G_0 = 0` and

```text
T_s(G)(u) = max( G(u) - G(s), s u ),      G_i = T_{s_i}(G_{i-1}).
```

Then `x_i - x_{i-1} = G_{i-1}(s_i)` for `i >= 2`, `G_0(s_1) = 0`, and
`ell(w) = sum_i G_{i-1}(s_i)`. Every `G_i` is convex, nondecreasing,
piecewise linear, `G_i(0) = 0`, with slopes in `[0,1]`.

*Proof.* Put `F_i(u) = max_{j<=i} (x_j + s_j u)`. Recursion (2) says
`x_{i+1} = F_i(s_{i+1})`. Since `x` is nondecreasing, `F_i(0) = x_i`. With
`G_i = F_i - x_i`,
`G_{i+1}(u) = max(F_i(u), x_{i+1} + s_{i+1} u) - x_{i+1}
= max(G_i(u) - G_i(s_{i+1}), s_{i+1} u)`. ∎

The state `G` is an upper envelope of lines `-d_j + s_j u`, where `d_j` is
the distance from point `j` to the last point. This is a max-plus linear
system in the positions; the average-cost reading is: state `G`, control
`s`, cost `G(s)`, with the empirical distribution of `s^2` prescribed
(uniform on `[0,1]`).

Check (`explore/g0_reformulation_check.py`): exact equality with recursion
(2) on 400 random words with rational signs; agreement to `7e-16` relative
on 60 float words; on the `n = 3200` witness both give `1416.0701664083`,
the certificate's span to `3e-12`; the increasing order gives
`ell/n = 0.4999999` at `n = 4000`. Along the witness the envelope has at most 4 live
lines and 1.26 on average.

## 2. Weak duality

**Proposition 2.** Let `h` be a bounded function on the set of reachable
states, `phi` a function on `[0,1]` and `c` a real number with

```text
G(s) + h(T_s G) - h(G) >= c + phi(s)     for every reachable G and s in [0,1].
```

Then `ell(w) >= N c + sum_i phi(s_i) - osc(h)` for every word of length `N`.
If `a -> phi(sqrt(a))` is Riemann integrable, `E >= c + int_0^1 phi(sqrt(a)) da`.

*Proof.* Sum along the word; the `h` terms telescope. Apply it to an optimal
order of the marks `i/n` and divide by `n`. ∎

There is no `1/k` or `1/r` loss: the inequality is used at the actual signs.
The same statement holds for any reduced model whose positions are lower
bounds of the true ones (drop lines of the envelope by any rule); Section 4
uses one.

## 3. C_term as a special case

Fix `a_0` in `(0,1)`, `s_0 = sqrt(a_0)`, `c_0 = 1 + a_0`, and on `[s_0,1]`

```text
sigma(s) = sqrt(c_0 - s^2),    alpha(s) = s_*^2/2 + int_{s_*}^{s} sigma,
s_* = sqrt(c_0/2).
```

`sigma` is a decreasing involution of `[s_0,1]` with fixed point `s_*`; in
marks it is `a -> 1 + a_0 - a`.

**Proposition 3.** (i) `s u >= alpha(s) + alpha(u)` on `[s_0,1]^2`, with
equality exactly for `u = sigma(s)`. (ii) The functional
`h(G) = min_{u in [s_0,1]} [G(u) - alpha(u)]` satisfies the hypothesis of
Proposition 2 with `c = 0`, `phi = 2 alpha` on `[s_0,1]` and `phi = 0` below
`s_0`. (iii) Hence `E >= int_{a_0}^1 sqrt(a (1 + a_0 - a)) da`, and the
maximum over `a_0` is `pi C_term`.

*Proof.* (i) For fixed `s`, `u -> s u - alpha(u)` has derivative
`s - sigma(u)`, negative before `sigma(s)` and positive after. Its minimum
`F(s) = s sigma(s) - alpha(sigma(s))` has `F' = sigma = alpha'` and
`F(s_*) = alpha(s_*)`, so `F = alpha`.
(ii) If `s >= s_0`: `T_s G >= s u` gives `h(T_s G) >= min_u [s u - alpha(u)]
= alpha(s)`, and `h(G) <= G(s) - alpha(s)`; so the left side is at least
`2 alpha(s)`. If `s < s_0`: `T_s G >= G - G(s)` gives
`h(T_s G) >= h(G) - G(s)`. `h` is bounded because `0 <= G <= 1`.
(iii) `int_{a_0}^1 2 alpha(sqrt(a)) da = int_{a_0}^1 [alpha(s) +
alpha(sigma(s))] da = int_{a_0}^1 s sigma(s) da`, because `a -> 1 + a_0 - a`
preserves Lebesgue measure. The integral is the terminal-subset chain value
`rho(lambda)/lambda^2` of the ledger with `lambda = 1/a_0`. ∎

Float check (`explore/sanity_checks.py`, S3): the maximum over `a_0` is at
`a_0 = 0.1950200948`, value `0.1405690808452568`, and the dual integral
gives the same number; the ledger has `C_term = 0.1405690808452567...`.
Exact remark: with `tau = cos(tau)`, `pi C_term = tau/(1 + sin tau) =
sqrt(a_0)` at the optimal `a_0 = 1/lambda_*`.

The potential of Proposition 3 reads one number off the state: the best
line of the envelope against one fixed price list. It cannot see that the
chain `1, a_0, 1, a_0, ...` is infeasible: two marks `1` need distance `1`,
the chain gives `2 sqrt(a_0) = 0.883`.

## 4. The second-neighbour bound on a terminal subset

Fix `s_0` in `(0,1)`. For a word `w` let `r_1, ..., r_M` be its signs
`>= s_0`, in the order of `w`. Put

```text
psi(t,s,u) = max( s u, t u - s t ) = s u + [ t u - s (t + u) ]_+ .
```

**Lemma 4.** `ell(w) >= r_1 r_2 + sum_{p=3}^{M} psi(r_{p-2}, r_{p-1}, r_p)`
for `M >= 2`.

*Proof.* Deleting points keeps a placement feasible, so the positions of the
kept points satisfy `x_b - x_a >= r_a r_b` for all `a < b`; hence `ell(w)` is
at least the weight of any increasing path `1 = p_0 < p_1 < ... = M` in the
kept sequence. Let `gain_q = r_{q-1} r_{q+1} - r_q (r_{q-1} + r_{q+1})` for
`2 <= q <= M-1` and `S = {q : gain_q > 0}`. If `q` is in `S` then
`r_{q-1} r_{q+1} > r_q r_{q+1}` and `r_{q-1} r_{q+1} > r_q r_{q-1}`, so `r_q`
is strictly smaller than both neighbours (all `r >= s_0 > 0`). Two consecutive
indices cannot both be strict local minima, so `S` contains no two
consecutive indices and the path through all indices outside `S` has steps
of length 1 or 2. Its weight is `sum_{p=2}^{M} r_{p-1} r_p + sum_{q in S}
gain_q`, which is the displayed sum. ∎

The inequality holds for the whole sum, not step by step: a single increment
`x_p - x_{p-1}` can be smaller than `psi`.

**Theorem 5.** Let `phi: [s_0,1] -> R` be continuous and `h: [s_0,1]^2 -> R`
bounded with

```text
(D)   max( s u, t u - s t ) + h(s,u) - h(t,s) >= phi(u)
      for all t, s, u in [s_0, 1].
```

Then `E >= J := int_{s_0}^{1} 2 s phi(s) ds`, that is `C_* >= J/pi`.

*Proof.* Let `w` be an optimal order of the marks `i/n`. Sum (D) at
`(r_{p-2}, r_{p-1}, r_p)` for `p = 3, ..., M` and use Lemma 4:

```text
b_n >= sum_{p=3}^{M} phi(r_p) + h(r_1, r_2) - h(r_{M-1}, r_M)
    >= sum_{i : i/n >= s_0^2} phi(sqrt(i/n)) - 2 sup|phi| - osc(h).
```

For `M < 3` the right side is at most `2 sup|phi|` minus itself, and
`b_n >= 0`. Divide by `n`: the sum is a Riemann sum of the continuous
function `a -> phi(sqrt(a))` on `[s_0^2, 1]`, with limit
`int_{s_0^2}^1 phi(sqrt(a)) da = J`. `E = lim b_n/n` exists by the limit
theorem. ∎

Without the existence of the limit the same proof gives
`liminf b_n/n >= J`, and the left inequality of (6) in the limit note,
`b_n/(pi n) - 1/n <= R^*(n)/n^2`, gives `liminf R^*(n)/n^2 >= J/pi`.

In the language of Section 2 this is a reduced model that keeps the last two
kept points; `h` is the potential on its two-dimensional state `(t,s)`.
Proposition 3 is the case `h(t,s) = alpha(s)`.

**Lemma 6 (corner test).** Let `phi` be continuous piecewise linear and `h`
continuous piecewise bilinear on a tensor grid
`s_0 = sigma_0 < ... < sigma_k = 1` (the same grid on both arguments of `h`).
On a box `B` inside one grid cell `[sigma_I, sigma_{I+1}] x [sigma_J,
sigma_{J+1}] x [sigma_L, sigma_{L+1}]` of the variables `(t,s,u)`,

```text
P0 = s u       + h(s,u) - h(t,s) - phi(u),
P1 = t u - s t + h(s,u) - h(t,s) - phi(u)
```

are affine in each variable separately. Hence each attains its minimum over
`B` at a corner, and (D) holds on `B` if `P0 >= 0` at the 8 corners or
`P1 >= 0` at the 8 corners.

*Proof.* `h(s,u)` is bilinear for `(s,u)` in the cell `J x L` and `h(t,s)`
for `(t,s)` in the cell `I x J`; `phi(u)`, `s u`, `t u`, `s t` are affine in
each variable. A function affine in each variable separately is, along every
coordinate segment, affine, so a minimiser can be moved to a corner. Finally
`max(su, tu - st)` dominates both `su` and `tu - st`. ∎

When neither test passes, the box is cut into 8 halves and the test is
repeated. The `k^3` closed cells cover `[s_0,1]^3`.

**Remark 7.** If `s_0 >= sqrt(2) - 1` the sum in Lemma 4 equals the exact
fixed-order span of the kept subsequence: for `p, q` in `[s_0,1]` and two
intermediate signs `x, y >= s_0`,
`p x + x y + y q - p q >= s_0 (p + q) + s_0^2 - p q`, a bilinear function of
`(p,q)` whose corner values are `2 s_0 + s_0^2 - 1 >= 0` and `2 s_0^2 > 0`.
So no edge of lag 3 or more improves a path, and paths with steps 1 and 2
give the sum of Lemma 4. For such `s_0` the method computes the asymptotic
constant of the truncated mark law exactly, up to discretisation. The same
threshold `sqrt(2) - 1` is reported for the linear case of the shelf problem
(Alt et al.; read from a summary, to be rechecked). The certificate below uses `s_0 = 2/5`, just
under `sqrt(2) - 1 = 0.4142`, where Lemma 4 is a slightly lossy bound; the
float optimum over the cutoff is there (Section 6).

## 5. The certificate

`cert/m2_s0_2over5_k128_d3.json` stores, as integers, a uniform grid
`sigma_j = N_j / Q` with `s_0 = 2/5`, `k = 128`, `Q = 640`, and
`phi(sigma_l) = PHI_l / D`, `h(sigma_i, sigma_j) = H[i][j] / D`, `D = 2^46`.

`cert/verify_m2_certificate.py` (standard library, `python -I -S`) checks:

```text
V1  schema, integer types, sizes
V2  0 < N_0 < N_1 < ... < N_k = Q
V3  (D) on each of the k^3 cells by the corner test, dyadic depth <= 3
V4  J exactly, and claim * pi_upper <= J  (Machin series, rational)
V5  claim > 0.1405794689
```

All tests in V3 are sign tests of integers: at a lattice point of a cell,
`P0` and `P1` times `D Q^2 n^2` (`n = 2^depth`) are integer polynomials in
the stored data. Cells whose 8 corners have `P0 >= 0` are recognised by a
shortcut that compares `max_i H[i][j]` with a threshold; `--paranoid` runs
the general test on every cell and gives the same counts.

Recorded run (`logs/verify_k128_d3.log`):

```text
cells 2097152 = fast-P0 2073408 + P0 0 + P1 22306 + subdivided 1438
boxes 64576, deepest level 3
J = int 2 s phi ds   >= 0.442461379530693
J / pi_upper         >= 0.140839831359137
claim                 = 0.140839831359
```

**Corollary 8.** `C_* >= 0.140839831359`.

The generator `cert/generate_m2_certificate.py` is not part of the proof. It
solves a float LP for `(phi, h)` (HiGHS), rounds to multiples of `2^-46`,
lowers `phi` by the smallest uniform amount for which its own exact test
passes (one unit, `1.4e-14`), and writes the file. Two reductions keep the
LP small: `h(t,s)` is free only where `t (1 - s) > s` can hold in a
neighbouring cell (946 node pairs) and equals a function of `s` elsewhere;
on cells where `t u - s (t + u)` changes sign the constraint `P0 >= 0` is
imposed at the corners of the sign-changing leaves of a depth-3 dyadic
subdivision. The second is justified by a short argument (on the part of a
cell where `g <= 0` a multi-affine `P0` is minimal at a cell corner or on
the surface `g = 0`); the verifier does not rely on it.

Negative controls (`controls/tamper_controls.py`,
`logs/tamper_controls_k128_d3.log`): 31 controls, all rejected; the
unaltered file is accepted. Among them: `phi` raised by
`1e-9` everywhere; the tightest `t`-dependent entry of `h` raised past its
slack; `h` made independent of `t` (the chain-only potential: (D) then
reduces to a pair inequality, a chain bound on the subset `[0.16, 1]`); a
hand-built one-cell file that is fine at all 8 corners and false inside the
cell, which only the subdivision can reject; depth forced to 0; `D` doubled
or halved; the claim raised by `1e-6`; malformed types and sizes.

Float tests of the argument, not premises (`explore/sanity_checks.py`):
Lemma 4 on 300 random words; equality in Remark 7; and the telescoped
inequality of Theorem 5 evaluated with the stored `(phi, h)` on 200 random
permutations and on the `n = 3200` witness.

## 6. Where C_* sits (heuristic)

Float LP values divided by `pi` (`explore/lp_scan.py`, `logs/lp_scan_*.log`).
They are not certified; only the file of Section 5 is.

| cutoff `a_0 = s_0^2` (k = 96, depth 2) | LP / pi |
|---:|---:|
| 0.100 | 0.14034889 |
| 0.120 | 0.14068483 |
| 0.140 | 0.14079426 |
| 0.150 | 0.14080826 |
| 0.160 | 0.14081149 |
| 0.170 | 0.14080734 |
| 0.180 | 0.14078211 |
| 0.195 | 0.14070055 |
| 0.210 | 0.14055006 |

| `s_0 = 2/5` | depth 2 | depth 3 |
|---:|---:|---:|
| k = 96 | 0.14081149 | 0.14083297 |
| k = 128 | 0.14082481 | 0.14083983 |
| k = 192 | 0.14083409 | 0.14084501 |

The gap between depths 2 and 3 fits an error `0.0154 / (k 2^depth)`, which
puts the limit of the method at `s_0 = 2/5` near `0.140855`. The entries
`k = 128` depth 3 and `k = 192` were recorded during the session with an
earlier copy of the same LP builder (`logs/lp_scan_session_k192.log`, 288 s
for the last one); `lp_scan.py` does not rerun them.

Reading. (a) Certified floor `0.1408398`; float floor of this relaxation
about `0.140855`. (b) On the `n = 3200` witness the kept subsequence at
`a_0` between `0.10` and `0.17` already has second-neighbour sum equal to
the full span (`0.442522 n`), so the witness pays for nothing that the
relaxation does not see. (c) The witness' span is `0.1408591 pi n`; closing
it into a cycle costs `0.956`, or `0.859` after a local repair of the seam
(`explore/seam_search.py`, float, `logs/seam_search_seed2.log`):
circumference `/ (pi n) = 0.1409446`. A
cyclic placement would give `C_* <= 0.1409446` through `E <= e_n` of the
limit note; it was not certified here. (d) The `1/n` extrapolation of the
witness ladder in `paper_assets/line_upper/NOTE.md` gives `0.14090`.

**Estimate (heuristic):** `C_*` lies in `[0.14085, 0.14091]`, with the upper
end depending on how the `O(1/n)` end effect of the line witnesses is read.
What the relaxation does not charge is the room for the marks just below the
cutoff: in a chain paired as `a <-> 1.16 - a` the widest gap holds a floating
mark of at most `0.145`, so marks between `0.145` and `0.16` either join the
chain or distort it.

### The quadratic profile (float, optional part of the task)

Theorem 5 does not use the mark law except in `J`: for marks `(i/n)^2` the
signs `i/n` are uniform and `J = int_{s_0}^1 phi(s) ds`. The same LP with
that objective (`explore/lp_scan.py quadratic`, `logs/lp_scan_quadratic.log`)
gives, at `k = 96`, depth 2:

| `s_0` | LP / pi | minus `(434 + 4 sqrt 2)/(1587 pi) = 0.0881834` |
|---:|---:|---:|
| 0.34 | 0.08830724 | +1.24e-4 |
| 0.38 | 0.08832745 | +1.44e-4 |
| 0.40 | 0.08824739 | +0.64e-4 |
| 0.42 | 0.08808979 | -0.94e-4 |

These are float LP values. No certificate was produced for `C_2`: the
verifier of Section 5 integrates against `2 s ds` and compares with the
`C_*` threshold. A certified `C_2 >= 0.0883` needs those two lines changed
and a run of the same pipeline; it would also be conditional on the
radius-profile limit of Paper II, like the existing `C_2` endpoints.

## 7. Literature (searched 2026-12-18, summaries only)

The line model is the shelf problem of Alt, Buchin, Chaplick, Cheong,
Kindermann, Knauer and Stehn, *Placing your coins on a shelf*, J. Comput.
Geom. 9 (2018); it uses sizes `sqrt(r)` and a greedy algorithm, and treats
the "linear case" in which only consecutive discs touch (radius ratio below
4). No source was found for the envelope state of Proposition 1, for a
second-neighbour relaxation, or for the asymptotic constant of radii
`1, ..., n` outside the author's own papers. Closest frameworks for
Proposition 2: constrained ergodic optimisation (Garibaldi and Lopes,
*Functions for relative maximization*, Dyn. Syst. 2007; Jenkinson's survey,
Ergodic Theory Dynam. Systems 2019, where `h` is a sub-action),
Collatz-Wielandt bounds for max-plus maps (Gaubert and Gunawardena, Trans.
AMS 2004), and the occupation-measure LP of constrained Markov decision
processes (Altman 1999). Theorem numbers and page data were read from
abstracts and must be rechecked before any citation.

## 8. Limits and open points

The points of this list are as written on 2026-12-18. The status on
2026-12-20 follows them.

- The result is author-internal. Identifying the bound with `C_*` rests on
  the limit theorem (`E = lim b_n/n`), itself proved in the repository and
  not yet accepted externally; the `liminf` form does not need it.
- A separate agent refereed Lemma 4, Theorem 5, Lemma 6 and the verifier
  adversarially before this note was closed: its own exact evaluation of (D)
  at all `129^3` node triples and at 260,000 rational interior points, its
  own corner test on all cells (same counts), a fuzz of the verifier on 1500
  small random certificates against a dense oracle (no unsound accept), and a
  float search for words violating the telescoped inequality (none; smallest
  gap `0.607` at `n = 3200`). It found no error in the chain; its four
  remarks (a wrong cross-reference, a missing interior-only control, two
  wordings) are incorporated. This is not an independent review in the sense
  of `RINGMIN_REVIEW_PROTOCOL.md`.
- The slack of (D) is of order `1e-15` at the tight nodes, so validity rests
  on exact integer arithmetic, not on a numerical margin.
- Theorem 5 charges nothing for marks below `s_0^2 = 0.16` and, for
  `s_0 < sqrt(2) - 1`, ignores edges of lag 3 or more among kept marks.
- The certificate is `1.5e-5` below the float limit of its own relaxation;
  a finer grid or deeper subdivision closes most of that at LP cost only
  (verification of the present file takes under a second).
- Goal 3 of the task (microscopic structure, closed form) was not started:
  the bracket is `1.2e-4` wide, not `1e-6`.
- Next step: a relaxation that also charges the floating marks, by taking in
  each gap between consecutive kept marks the larger of the direct edge and
  the chain through the marks in the gap. Its potential has a state of
  dimension 3 to 4. On the upper side, certify the cyclic closure and search
  cyclic words directly.
- For `C_2` only the float LP was run (Section 6); no certificate exists.

**Status on 2026-12-20.**

- Merged. `main` was fast-forwarded from `4e02eb5` to `190436f` on
  2026-12-20; the files of this folder are those of `7803f90`.
- Adversarial review of 2026-12-20. By the author's report, a separate
  read-only session on commit `190436f` reviewed Lemma 4, Theorem 5 and
  Lemma 6 of this note, together with Theorem U, Lemma W and Theorem Q of
  the later note. It found no gap and no counterexample. With code of its
  own it re-proved inequality (D) for the pair `(phi, h)` of Section 5 and
  for the two pairs of the later note. Its report and its code are not
  tracked in this repository.
- Not covered by that review: the limit theorem (`E = lim b_n/n` and
  `C_* = E/pi`), on which Corollary 8 depends; the radius-profile limit of
  Paper II, which the reading of a bound as a bound on `C_2` needs; the
  generator `cert/generate_m2_certificate.py`, which is not part of the
  proof; the negative controls of `controls/tamper_controls.py`.
  Propositions 1 to 3 and Remark 7 are not in the list of what it reviewed;
  Corollary 8 does not use them. The report names no independent check of
  the step from (D) to the decimal endpoint (check V4 of Section 5: the
  exact integral and the bound on pi); that step rests on the verifier.
- It is not the review of `RINGMIN_REVIEW_PROTOCOL.md`. No review under that
  protocol is recorded for this note in this repository; its registry was
  not read.
- Taken up by the later note: a finer certificate for Theorem 5
  (`C_* >= 0.140859570128`), certified cyclic words on the upper side, and
  a certificate for the quadratic profile, conditional on Paper II. The
  bullets above on the float limit of the relaxation, on the next step and
  on `C_2` describe 2026-12-18.

## 9. Layout and reproduction

```text
NOTE.md                              this note
cert/generate_m2_certificate.py      generator (numpy, scipy), untrusted
cert/m2_s0_2over5_k128_d3.json       certificate
cert/verify_m2_certificate.py        independent exact verifier (standard library)
controls/tamper_controls.py          31 negative controls and one positive
explore/g0_reformulation_check.py    Proposition 1 against recursion (2)
explore/sanity_checks.py             float tests of Lemma 4, Remark 7, Prop. 3, Thm. 5
explore/lp_scan.py                   float LP scans of Section 6 (C_* and C_2)
explore/seam_search.py               float repair of the cyclic seam
logs/                                outputs of the recorded runs
```

Environment: Windows 11, 16 logical cores, Python 3.14.3, numpy 2.4.3,
scipy 1.17.1 (HiGHS). Run from `research/fable_cstar_2026-12/`.

| Command | Time |
|---|---|
| `python explore/g0_reformulation_check.py` | 1 s |
| `python cert/generate_m2_certificate.py --s0 2/5 --k 128 --depth 3 --out cert/m2_s0_2over5_k128_d3.json` | 85 s |
| `python -I -S cert/verify_m2_certificate.py cert/m2_s0_2over5_k128_d3.json` | 1 s |
| the same with `--paranoid` (no shortcut) | 37 s |
| `python -I controls/tamper_controls.py cert/m2_s0_2over5_k128_d3.json` | 6 s |
| `python explore/sanity_checks.py cert/m2_s0_2over5_k128_d3.json` | 2 s |
| `python explore/lp_scan.py cutoff`, `... grid`, `... quadratic` | 2, 3 and 4 minutes |
| `python explore/seam_search.py OUT.json 2 12000` | 4 s |

```text
sha256  25a9937e7ccfee9af076fdcd4b0beb87364ab41fd602976072af4a5b41c3da31  cert/m2_s0_2over5_k128_d3.json
```

The LP solution depends on the solver version; a regenerated file need not
be byte-identical, and any file that the verifier accepts proves its own
claim.

Not run: `python -m pytest`, `verify.py` (no tracked file changed); hosted
CI; any external review.
