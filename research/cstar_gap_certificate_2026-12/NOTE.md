# A certified lower bound for C_* from the gap duality

```text
run_on=2026-12-21 and 2026-12-22
base=research/cstar-structure-2026-12 @ 8054de5
branch=research/cstar-gap-certificate-2026-12
mode=STRICT (mathematical claims, certification logic)
state=on main at 55a60a7 (2026-12-22); author-internal; independent read-only review of 2026-12-22 (Section 9); lower endpoint of the ledger since 2026-12-22; no review under RINGMIN_REVIEW_PROTOCOL.md
scope=new files under research/cstar_gap_certificate_2026-12/ only
status_updated=2026-12-22 (this header, the paragraph "Status on 2026-12-22", status phrases in Sections 0, 4.3 and 9, three corrections in Sections 2.1, 4.2 and 9, the status blocks of Sections 9, 10, 12 and 13; proofs, certificates, verifier, scripts, tests and logs unchanged)
```

No manuscript, submitted package, tag, ledger, status file, roadmap,
existing certificate or existing verifier was changed, and nothing under
`research/cstar_structure_2026-12/`. The certified enclosure
`0.140859570128 <= C_* <= 0.140862974434` of
`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md` is **unchanged** by this note: the
bound below is not a ledger endpoint. As in the three December notes, the
dossier of `AGENTS.md` Section 6 is folded into this note (Section 12).

Status on 2026-12-22. The paragraph above describes the run of 2026-12-21
and 2026-12-22, on its branch. This folder is on `main` since `55a60a7`,
the commit that added it. An independent read-only session reviewed the
chain on that commit on the same day; Section 9 records what it covered
and what it did not. After it, a separate task,
`ops/TASK-20261222__cstar_gap_lower_endpoint/`, entered the bound below
in the ledger as the lower endpoint of `C_*`: the entry is
"Second-neighbour and cyclic-word certificates: narrower endpoints
(December 2026 notes)" of `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`. Where
the text below says "the lower endpoint of the ledger" or "the present
lower endpoint", it means `0.140859570128`, the endpoint until that task;
that bound stays true and comes from a different method.

Below, the *structure note* is `research/cstar_structure_2026-12/NOTE.md`,
the *December 18 note* is `research/fable_cstar_2026-12/NOTE.md`, the
*bracket note* is `research/cstar_bracket_2026-12/NOTE.md`, and the *limit
note* is `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md`.

## 0. Result

The structure note left a float estimate, `C_* >~ 0.14086186`, from a
linear program whose constraint (G) was only sampled. This note turns it
into a statement checked in exact arithmetic on the whole domain.

```text
C_* >= 0.140861865114
```

It is `2.295e-6` above the lower endpoint of the ledger, `1.109e-6` below
the upper one, and `7.2e-8` below `C_1 = 0.140861936783` of Proposition S.

What it rests on:

1. Lemma S, its corollary and Proposition G of the structure note, read
   again here adversarially (Section 2): no error found, no counterexample
   in exact arithmetic. They were author-internal and unreviewed when this
   was written; the review of 2026-12-22 is recorded in Section 9.
2. Four short lemmas that reduce (G), for piecewise-linear potentials, to
   finitely many sign tests on integers (Section 3). New here, with hand
   proofs; unreviewed when this was written (Section 9).
3. A stored pair of potentials `(a, R)` with rational nodes and an exact
   verifier, standard library only, which proves (G) for it on every pair of
   backbone signs, every number of hosted signs and every hosted sign
   (Section 4): `PASS` in 12 seconds.
4. The limit theorem of the limit note, as for the ledger endpoints.

| Claim | Class |
|---|---|
| Lemma S, its corollary, the gap spans, Proposition G (Section 2) | exact theorems with hand proofs; author-internal; read twice (structure note, Section 8; here); independent review of 2026-12-22 (Section 9); no review under the protocol |
| Lemmas D, M, V, K and Theorem C (Section 3) | exact theorems with hand proofs; new here; author-internal; independent review of 2026-12-22 (Section 9); no review under the protocol |
| Checks V2 to V5 on `cert/gap_n1600.json`: inequality (G) for the stored `(a, R)` | computer-certified finite result (exact integers) |
| `D(a, R) >= 0.442530600614813` for that file | computer-certified finite result (exact rationals) |
| `C_* >= 0.140861865114` | proved corollary of Proposition G, of Theorem C, of the certified checks and of the limit theorem, on which it depends; the lower endpoint of the ledger since 2026-12-22 (status paragraph above; review record in Section 9) |
| `C_* >= 0.140861433457` from the reduced file `cert/gap_n200.json` | same class; superseded by the line above |
| The float linear program, its value, the margin `delta = 1e-7` and why it is needed (Section 5) | numerical observations; the generator is not part of the proof |
| 43 negative controls rejected; seeded exact tests without a counterexample (Sections 6 and 7) | engineering facts; tests, not premises |
| The enclosure becomes `[0.140861865114, 0.140862974434]`, `1.11e-6` wide against `3.40e-6` | consequence; not recorded by the task of this note; recorded in the ledger on 2026-12-22 by the later task of the status paragraph above |
| `C_1 - 0.140861865114 = 7.2e-8` | numerical observation; `C_1` is unreviewed and is not in the ledger |

## 1. What counts as failure

Written on 2026-12-21 after the adversarial reading of Section 2 and its
exact tests (`checks/adversarial_checks.py`), and before the linear program
was run, before the verifier existed and before any potential was rounded.
Not changed afterwards.

- **F1 (stop).** A counterexample, in exact arithmetic, to Lemma S, to its
  corollary, to the gap spans, to Proposition G or to one of the reductions
  of (G) used by the verifier. Then nothing is certified and the task stops
  with a report.
- **F2.** The only certified statement is the one the exact verifier prints
  `PASS` for, on the stored file, with the standard library alone
  (`python -I -S`). A float value, a sampled check or a value printed by the
  generator is never reported as certified.
- **F3.** The verifier must prove (G) on the whole domain: every pair of
  backbone signs, every number of hosted signs, every hosted sign. A step
  that holds only at sample points, or only under a hypothesis that the
  verifier does not check (monotonicity of `R`, a sign, a range), is a
  failure of the verifier.
- **F4 (consistency).** The claim must not exceed the certified upper
  endpoint `0.140862974434`, nor `C_1 = 0.140861936783` of Proposition S
  (unreviewed). A lower bound above either is not a result: it means an
  error in Proposition G, in the verifier or in the upper side, and the task
  stops with a report.
- **F5 (size).** The target is a claim near `0.1408618`; a claim from
  `0.1408615` up is a step of `1.9e-6` and counts. A claim that does not
  exceed the present lower endpoint `0.140859570128` is rejected by the
  verifier itself. Between the two it is recorded as a negative result on
  the method.
- **F6 (controls).** Every negative control must be rejected and the
  unaltered file accepted. A control that is accepted is a failure, unless
  the altered file is shown to satisfy (G), in which case the control was
  wrong and is recorded as such.
- **F7 (random gaps).** A gap with rational signs, of any length, on which
  the exact span is below the right side of (G) for the stored potentials is
  a counterexample to what the verifier accepted: failure, stop.
- **F8 (cost).** The full verification is first estimated on a reduced
  certificate. Above one hour of estimated time the run is not started and
  the cost is reported instead.
- **F9 (margin).** The potentials are those of the float linear program,
  with `a` lowered uniformly by `delta/2`. `delta` is the smallest multiple
  of `5e-9` for which the verifier passes; nothing else is tuned on the
  outcome of the verifier. Lowering `a` by `delta/2` costs `3 delta/4` on
  `D` and `0.239 delta` on `C`.

The outcome against each criterion is in Section 8.

## 2. Adversarial reading of Lemma S and Proposition G

The statements are those of the structure note, Sections 2 and 6.1. The
proofs below were written again from the statements, without following the
original ones, and each step was attacked with exact arithmetic
(`checks/adversarial_checks.py`, code of this task only).

### 2.1 Setting

A *sign* is a number in `(0, 1]`; a mark `u` has the sign `sqrt(u)`. A
*word* is a finite sequence of signs `s_1, ..., s_L`. A *placement* of the
word is a nondecreasing sequence of positions with
`x_k - x_i >= s_i s_k` for all `i < k`; its span is `x_L - x_1`, and
`span(w)` is the smallest span. By the limit note, Section 1, the smallest
span is attained by `x_1 = 0`, `x_k = max_{j<k} (x_j + s_j s_k)`, and `b_n`
is the smallest `span(w)` over the orders `w` of the marks `i/n`,
`i = 1, ..., n`. By the limit theorem, `E = lim b_n/n` exists and
`C_* = E/pi`: the limit note states this in its Section 1, display (3),
and proves it in its Sections 2 (inequality (6)) and 3.

A sign is *backbone* if it is at least `1/2` and *hosted* if it is below
`1/2`. A *gap* is a word `(x; f_1, ..., f_m; y)` with `x, y` backbone and
`f_1, ..., f_m` hosted, `m >= 0`.

### 2.2 Lemma S and the decomposition into gaps

**Lemma S.** Let `i < p < k` be three points of a word with `s_p >= 1/2`.
A nondecreasing sequence of positions that satisfies the constraints
`(i, p)` and `(p, k)` satisfies `(i, k)`.

*Proof.* `x_k - x_i = (x_k - x_p) + (x_p - x_i) >= s_p (s_i + s_k)
>= (s_i + s_k)/2 >= sqrt(s_i s_k) >= s_i s_k`: the hypothesis, the
inequality of the means, and `t >= t^2` for `t = sqrt(s_i s_k)` in
`[0, 1]`. ∎

The threshold is sharp: for the word `(1, s, 1)` with `s < 1/2` the two
constraints give only `2s < 1`.

**Corollary (gaps).** Let a word begin and end with a backbone sign, and
cut it at its backbone signs into the gaps `g_1, ..., g_r` (consecutive
gaps share a backbone sign). Then `span(w) = span(g_1) + ... + span(g_r)`.

*Proof.* `>=`: a placement of `w`, restricted to the points of `g_t`, is a
placement of `g_t`, so the distance between the two ends of `g_t` is at
least `span(g_t)`; these distances add up to the span.

`<=`: place every gap with its smallest span and put the gaps one after the
other, a shared sign at a shared position. Two points of the same gap
satisfy their constraint. Let `i < k` not belong to a common gap; then some
backbone point `p` lies strictly between them. By induction on `k - i` the
constraints `(i, p)` and `(p, k)` hold (both pairs are closer than `k - i`,
or lie in one gap), and Lemma S gives `(i, k)`. The glued sequence is a
placement of `w` of span `sum span(g_t)`. ∎

The structure note proves the corollary inside the recursion, in one line:
a predecessor `j` before the last backbone point `p` gives
`x_j + s_j s_k <= x_p + s_p s_k`. That line is correct:
`x_p - x_j >= s_j s_p` in the left-justified placement, and
`s_j s_p + s_p s_k - s_j s_k >= 0` is the inequality of Lemma S.

**Gap spans.** The recursion gives, for `m = 0, 1, 2`,

```text
span(x; y)       = x y
span(x; f; y)    = max( x y, f (x + y) )
span(x; f, g; y) = max( x y, f (x + y), g (x + y), x f + f g + g y )
```

(the weights of the paths from the first point to the last). For every `m`,
the path through all points gives

```text
span(x; f_1, ..., f_m; y) >= x f_1 + f_1 f_2 + ... + f_(m-1) f_m + f_m y .      (1)
```

### 2.3 Proposition G

**Proposition G.** Let `a: [1/2, 1] -> R` and `R: (0, 1/2] -> [0, inf)` be
bounded and Riemann integrable, and assume that for all backbone signs
`x, y`, every `m >= 0` and all hosted signs `f_1, ..., f_m`

```text
(G)    span(x; f_1, ..., f_m; y)  >=  a(x) + a(y) + R(f_1) + ... + R(f_m) .
```

Then

```text
E >= D(a, R) = int_{1/4}^{1} 2 a(sqrt u) du + int_0^{1/4} R(sqrt u) du
             = int_{1/2}^{1} 2 a(x) 2x dx   + int_0^{1/2} R(f) 2f df .
```

*Proof.* Step 1. Let `w` be an order of the marks `i/n` with
`span(w) = b_n` (there are finitely many orders), placed on `[0, b_n]`. Put
one new point of sign 1 at `-1` and one at `b_n + 1`. A constraint between
a new point and any other asks a distance of at most 1, and the two new
points are `b_n + 2 >= 1` apart. So the word `w' = (1; w; 1)` has
`span(w') <= b_n + 2`.

Step 2. `w'` begins and ends with a backbone sign. By the corollary its
span is the sum of the spans of its gaps.

Step 3. The ends of each gap are signs in `[1/2, 1]` and its inner signs
are below `1/2`, so (G) applies to it. Sum (G) over the gaps: a backbone
point of `w` is the right end of one gap and the left end of the next, so
it is counted twice; each new point is an end of one gap; a hosted point is
inside exactly one gap. Hence

```text
b_n + 2 >= sum_{n/4 <= i <= n} 2 a(sqrt(i/n)) + sum_{1 <= i < n/4} R(sqrt(i/n)) + 2 a(1) .
```

Step 4. Divide by `n`. The functions `u -> a(sqrt u)` on `[1/4, 1]` and
`u -> R(sqrt u)` on `(0, 1/4]` are bounded, and Riemann integrable because
the squaring map is Lipschitz and sends the null set of discontinuities of
`a` (of `R`) onto theirs. The two sums are Riemann sums with mesh `1/n`, up
to one boundary cell of weight `O(1/n)`, and `(2 a(1) - 2)/n -> 0`. The
limit is `E >= D(a, R)`; the second form of `D` is `u = x^2`. ∎

For the potentials of this note Step 4 needs no measure theory: they are
continuous and piecewise linear.

### 2.4 What was attacked, and the outcome

`checks/adversarial_checks.py`, seed 20261222, exact rationals throughout
(`logs/adversarial_checks_seed20261222.log`):

```text
A1  Lemma S: 56730 lattice triples (all s_p = 30/60..60/60, s_i <= s_k in 1/60..60/60),
    20000 random placements with slack; sharp at every tested sign below 1/2
A2  corollary: 2945 gaps of 600 random words, up to 7 hosted signs per gap, signs
    1/2 and 1 and near 1/2 over-represented; the glued placement satisfies ALL pair
    constraints and equals the left-justified one; with the threshold 2/5 it fails
A3  gap spans, m = 0, 1, 2: 6000 random gaps
A4  span(1; w; 1) <= span(w) + 2: 3000 random words; the value 2 is attained
A5  the counting of Step 3: 2000 random words, arbitrary potentials, exact identity
A6  deleting a hosted sign never lengthens a gap: 6000 gaps
A7-A10  the lemmas of Section 3 (below)
```

No counterexample. Three remarks, none of them an error:

1. Proposition G needs (G) only for hosted signs strictly below `1/2`. The
   value `R(1/2)` does not enter `D` (one point), but it enters the check
   of Section 3 through `K(1, 1)`, where the capacity is exactly `1/2`. The
   verifier proves the closed statement, which is stronger than needed.
2. The reduction of the structure note to `m <= 1` uses that `R` is
   nondecreasing. Here this is a property of the file that the verifier
   checks (V2), not an assumption.
3. The structure note reduced `m >= 3` to `S_int >= D_end`, `S_int >= 0`
   and left `m = 2` to the four-term maximum. Lemma M below asks
   `S_int >= 2 D_end` instead and covers `m = 2` as well, through the chain
   (1) alone. The stored potentials satisfy it with room (`0.1321` against
   `0.1269`), so the verifier needs no four-term test. The four-term span
   is what the random tests of Section 7 evaluate.

## 3. From (G) to finitely many sign tests

From here on `a` is continuous and piecewise linear on the nodes
`1/2 = x_0 < ... < x_N = 1`, and `R` is zero on `(0, f_0]`, continuous and
piecewise linear on the nodes `f_0 < ... < f_M = 1/2`, with `R(f_0) = 0`
and `R` nondecreasing; so `R >= 0`, and `R` is piecewise linear on
`(0, 1/2]` with breakpoints `f_0, ..., f_M`. Write

```text
theta(x, y) = x y/(x + y)                           the capacity of (x, y), in signs
K(x, y)     = x y - a(x) - a(y) - R(theta(x, y))    for x, y in [1/2, 1]
W(x, y, f)  = f (x + y) - a(x) - a(y) - R(f) .
```

`theta` is increasing in each variable and maps `[1/2, 1]^2` onto
`[1/4, 1/2]`. A hosted sign `f` *fits* in `(x, y)` when `f <= theta(x, y)`,
that is `f (x + y) <= x y`.

**Lemma D (dropping).** If (G) holds for every gap all of whose hosted
signs have `R > 0`, then (G) holds for every gap.

*Proof.* Delete from a gap the hosted signs with `R = 0`. A placement of
the gap, restricted to the remaining points, is a placement of the shorter
gap, so the span does not increase; the right side of (G) does not change. ∎

**Lemma M (two or more hosted signs).** Let `f_+` be the last node with
`R = 0`, and

```text
D_end = max [ a(x) + R(f)/2 - x f ]         over x in [1/2, 1], f in [f_+, 1/2],
S_int = min [ f g - (R(f) + R(g))/2 ]       over f, g in [f_+, 1/2].
```

Both are attained at pairs of nodes. If `S_int >= 0` and
`S_int >= 2 D_end`, then (G) holds for every gap with `m >= 2` hosted signs
that all have `R > 0`.

*Proof.* On a product of two cells `a(x) + R(f)/2 - x f` is affine in `x`
and in `f`, and `f g - (R(f) + R(g))/2` is affine in `f` and in `g`; a
function that is affine in each variable attains its extrema over a box at
corners. A hosted sign with `R > 0` lies in `(f_+, 1/2)`. By (1),

```text
span - a(x) - a(y) - sum R(f_i)
   >= [x f_1 - a(x) - R(f_1)/2] + [f_m y - a(y) - R(f_m)/2]
      + sum_{i<m} [f_i f_(i+1) - (R(f_i) + R(f_(i+1)))/2]
   >= -2 D_end + (m - 1) S_int = (S_int - 2 D_end) + (m - 2) S_int >= 0 .
```

Each `R(f_i)` is counted once: half in each of the two terms that contain
`f_i`. ∎

**Lemma V (at most one hosted sign).** Assume

- (K) `K(x, y) >= 0` for all `x, y` in `[1/2, 1]`, and
- (N) `W(x_i, x_k, f_j) >= 0` for every node `f_j` of `R` and all nodes
  `x_i, x_k` of `a` with `theta(x_i, x_k) <= f_j`.

Then (G) holds for `m = 0` and `m = 1`.

*Proof.* `m = 0`: `x y >= a(x) + a(y) + R(theta) >= a(x) + a(y)`.

`m = 1`, `f` fits: the span is `x y`, and `R(f) <= R(theta(x, y))` because
`R` is nondecreasing; so the slack of (G) is at least `K(x, y) >= 0`.

`m = 1`, `f > theta(x, y)`: the span is `f (x + y)` and the slack is
`W(x, y, f)`. Three moves, each to a point where `W` is not larger.

(i) In `f`. On the interval between two consecutive breakpoints of `R`
that contains `f`, cut at `theta(x, y)` if it falls inside, `W` is affine
in `f`. So `W(x, y, f)` is at least its value at one end: either
`f = theta(x, y)`, where `W = K(x, y) >= 0`, or a node `f_j >= theta(x, y)`.

(ii) In `x`, for a node `f_j >= theta(x, y)`. On the cell
`[x_i, x_(i+1)]` of `x`, `W(., y, f_j)` is affine. Moving `x` down to `x_i`
lowers `theta` and stays admissible. Moving `x` up either reaches
`x_(i+1)` with `theta <= f_j` still, or meets a point `x'` with
`theta(x', y) = f_j`, where `W(x', y, f_j) = K(x', y) >= 0`. So
`W(x, y, f_j)` is at least `0` or at least its value at a node `x_i` or
`x_(i+1)` of `a` at which `theta <= f_j`.

(iii) In `y`, with `x` at a node: the same. The move ends at `K >= 0` or at
a triple of nodes with `theta(x_i, x_k) <= f_j`, where (N) applies. ∎

**Lemma K (cell bound).** Let `B = [u_0, u_1] x [v_0, v_1]` lie in one cell
of the grid of `a` in each coordinate, and let the cells
`[f_j, f_(j+1)]`, `j_lo <= j < j_hi`, of `R` (with the cell `(0, f_0]`
counted as one more cell, where `R = 0`) cover
`[theta(u_0, v_0), theta(u_1, v_1)]`. Let `p, q > 0`, let `r_j >= 0` be the
slope of `R` on the cell `j`, and

```text
T(x, y)   = (q^2 x + p^2 y)/(p + q)^2 ,
L_j(x, y) = x y - a(x) - a(y) - R(f_j) - r_j (T(x, y) - f_j) .
```

If `L_j >= 0` at the four corners of `B` for every `j_lo <= j < j_hi`, then
`K >= 0` on `B`.

*Proof.* `T >= theta` on the positive quadrant:
`(x + y)(q^2 x + p^2 y) - (p + q)^2 x y = (q x - p y)^2 >= 0`. For `(x, y)`
in `B`, `theta(x, y)` lies between `theta(u_0, v_0)` and `theta(u_1, v_1)`,
hence in some cell `j` of the list, where
`R(theta) = R(f_j) + r_j (theta - f_j) <= R(f_j) + r_j (T - f_j)`. So
`K(x, y) >= L_j(x, y)`. On `B`, `L_j` is affine in `x` and in `y` (`a` is
affine on each side, `T` is linear), so it is at least its smallest corner
value. ∎

`T` is the tangent plane of the concave function `theta` at `(p, q)`; the
verifier takes the centre of the box. The bound loses
`r_j (q x - p y)^2 / ((p + q)^2 (x + y))`, of second order in the size of
the box, and nothing along the ray through the centre. Where `R` is not
convex, a cell `j` that `theta` reaches only on part of the box may fail on
the rest of it; the box is then cut. No convexity is assumed.

**Theorem C.** Let `(a, R)` be as above. If (K) holds on every box of a
subdivision of `[1/2, 1]^2` by Lemma K, and (N), `S_int >= 0` and
`S_int >= 2 D_end` hold, then (G) holds for all backbone signs, every `m`
and all hosted signs, and `C_* >= D(a, R)/pi`.

*Proof.* Lemma K gives (K); `K` is symmetric, so the cell pairs with
`i <= k` suffice. Lemmas V and M give (G) for the gaps whose hosted signs
all have `R > 0`, Lemma D for all gaps. Proposition G and the limit
theorem give the bound. ∎

Exact tests of the four lemmas on random piecewise-linear potentials with
random rational nodes, unrelated to the certificate
(`checks/adversarial_checks.py`):

```text
A7   chain (1) and its splitting, m = 2..7: 4000 gaps
A8   Lemma V: the three moves followed from 4000 random admissible points; every move
     goes to a value that is not larger; 2991 ends on the surface f = theta, where the
     value equals K exactly, and 24288 at triples of nodes with theta <= f_j
A9   Lemma K: T >= theta at 4000 random points, equality on the ray; K >= the smallest
     corner value at 23934 random points of random boxes, with R not convex in general
A10  corners for D_end and S_int: 4000 random cells
```

## 4. The certificate and the verifier

### 4.1 The stored file

`cert/gap_n1600.json`, schema `ringmin-cstar-gap-v1`, integers only:

```text
QX = 3200     x_nodes = 1600, 1601, ..., 3200       a(X_i/QX) = a_i/D     1601 nodes on [1/2, 1]
QF = 80000    f_nodes = 28800, 28807, ..., 40000    R(F_j/QF) = R_j/D     1601 nodes on [9/25, 1/2]
D = 2^50      max_depth = 8                         claim = [140861865114, 10^12]
```

`R` vanishes at its first 219 nodes, up to the sign `0.379075`, and is
positive at the other 1382. `a(1/2) = 0.057468962`, `a(1) = 0.442530938`,
`R(1/2) = 0.114938025`, and `K(1, 1) = 1 - 2 a(1) - R(1/2) = 1.000e-7`,
which is the margin of Section 5. Neither function is convex or concave on
its grid; no lemma asks for it.

### 4.2 What the verifier checks

`cert/verify_gap_certificate.py` imports `json`, `sys`, `bisect`,
`fractions` and `itertools` and nothing else; it is run with
`python -I -S`. It shares no code with the generator. Every decision of V2
to V5 is the sign of an integer; V6 and V7 compare exact rationals.

```text
V1  schema, types, sizes; duplicate keys refused
V2  X_0/QX = 1/2 < ... < X_N/QX = 1;  0 < F_0 < ... < F_M = QF/2;  R_0 = 0 <= R_1 <= ... <= R_M
V3  (K) on every cell pair i <= k, by Lemma K
V4  (N) at every node of R and every admissible pair of nodes of a
V5  S_int >= 0 and S_int >= 2 D_end over the nodes from f_+ on
V6  the exact value D(a, R), and claim * pi_upper <= D(a, R)
V7  claim > 0.140859570128
```

V2 gives the hypotheses on `(a, R)` of Section 3, so that V3, V4, V5 are
the hypotheses of Theorem C.

**V3.** A cell pair is the box `[x_i, x_(i+1)] x [x_k, x_(k+1)]`. A point of
it has dyadic coordinates: with `n = 2^max_depth` and `0 <= alpha <= n`,

```text
x = Xn/(QX n),  Xn = X_i (n - alpha) + X_(i+1) alpha ;     a(x) = An/(D n),  An = A_i (n - alpha) + A_(i+1) alpha .
```

For a box with corners `(Xn_0, Xn_1) x (Yn_0, Yn_1)` the cells of `R` that
the capacity can reach are found with integer division: `theta QF` lies
between `QF Xn_0 Yn_0 / ((Xn_0 + Yn_0) QX n)` and the same with index 1;
the floor of the first and the ceiling of the second are located among the
nodes `0, F_0, ..., F_M` by bisection. For each such cell `j`, with
`dF = F_(j+1) - F_j`, `dR = R_(j+1) - R_j` and
`(p, q) = (Xn_0 + Xn_1, Yn_0 + Yn_1)`, the number tested at each corner is

```text
L_j * [D dF QX^2 n^2 (p + q)^2]  =  Xn Yn D dF (p + q)^2  -  (An + Bn) QX^2 n dF (p + q)^2
                                    -  (R_j dF - dR F_j) QX^2 n^2 (p + q)^2  -  dR QF QX n (q^2 Xn + p^2 Yn) ,
```

an integer whose sign is the sign of `L_j` (the bracket is positive). If a
corner is negative for some `j`, the box is cut into four and each part is
tested again, with its own centre and its own list of cells; a failing box
of side `1/n` of a cell rejects the file. `max_depth` is at most 12.

**V4.** In units of `1/(D QF QX)`, `W(x_i, x_k, f_j) = w_i + w_k - R_j QF QX`
with `w_i = F_j X_i D - A_i QF QX`. For fixed `j` and `i` the admissible
`k` (`X_i X_k QF <= F_j (X_i + X_k) QX`) are an initial segment, which
shrinks as `i` grows; the test is `w_i + min_{k' <= k} w_k' >= R_j QF QX`.

**V5.** `D_end` is computed in units of `1/(2 D QX QF)` over all nodes of
`a` and the nodes `j >= j_0` of `R`, `S_int` in units of `1/(2 D QF^2)`
over the pairs `j_0 <= j <= l`, where `j_0` is the last index with
`R_j = 0`.

**V6.** On a cell `[lo, hi]` with values `v_0, v_1` of a linear `v`,
`int v(t) 2t dt = (hi - lo) (v_0 (2 lo + hi) + v_1 (lo + 2 hi))/3`; the sum
over the cells of `a` (twice) and of `R` is `D(a, R)`, a rational number.
`pi_upper = 16 A - 4 B`, with `A` a partial sum of the series of
`atan(1/5)` that ends with a positive term (31 terms) and `B` one of
`atan(1/239)` that ends with a negative term (12 terms): an upper bound for
`pi` by Machin's formula, `2.3e-45` above it.

### 4.3 The recorded run

`logs/verify_n1600.log`:

```text
$ python -I -S cert/verify_gap_certificate.py --quiet cert/gap_n1600.json
PASS cert/gap_n1600.json
  a: 1600 cells on [1/2, 1];  R: 1600 cells, R > 0 above the sign 0.379075;  max_depth = 8
  V3  K >= 0: cell pairs 1280800, of which subdivided 7; boxes 1280840, deepest level 2
  V4  one hosted sign above the capacity: 3354059673 node triples
  V5  two or more hosted signs: D_end = 0.063455937, S_int = 0.132068487 (rounded down), S_int >= max(0, 2 D_end)
  D(a, R)                      >= 0.442530600614813
  D(a, R) / pi_upper           >= 0.140861865114545
  claim (lower bound on C_*)    = 0.140861865114000
  claim - 0.140859570128        = 0.000002294986000
```

**Corollary C.** `C_* >= 0.140861865114`.

*Proof.* V2 to V5 are the hypotheses of Theorem C for the stored `(a, R)`,
and V6 gives `D(a, R)/pi >= D(a, R)/pi_upper >= claim`. ∎

Class: proved corollary of Proposition G, Theorem C, the certified checks
and the limit theorem, on which it depends. It is the lower endpoint of
the ledger since 2026-12-22 (status paragraph after the header); the
review record is in Section 9.

Consistency (F4): `0.140861865114 < C_1 = 0.140861936783 < 0.140862974434`.

## 5. Where the potentials come from

Nothing in this section is part of the proof: the statement is the one the
verifier proves on the stored file.

### 5.1 The float linear program

`generate/make_gap_certificate.py` solves the linear program of the
structure note, Section 6.2 (the construction is repeated, so that this
folder imports nothing from that one): `a` at the `N + 1` nodes of
`[1/2, 1]`, `R >= 0` nondecreasing at `N + 1` nodes of `[9/25, 1/2]`,
`K >= 0` at the pairs of nodes, `D(a, R)` maximal. HiGHS interior point
through scipy 1.17.1.

```text
N = 1600:  1284001 rows,  D = 0.442530675615,  D/pi = 0.140861888988        (logs/generate_n1600.log)
```

This is the value of the structure note (`D - E_1 = -1.502e-7` in its
table).

### 5.2 Rounding and margin

```text
a_i = floor( (a_i - delta/2) 2^50 )
R_j = floor( R_j 2^50 ),  set to 0 where the float value is below 1e-9, then made nondecreasing from the top down
claim = floor( D(a, R)/3.141592653589793239 * 10^12 ) / 10^12
```

Lowering `a` by `delta/2` raises `K` by `delta` everywhere and lowers `D`
by `(delta/2) int_{1/2}^{1} 4x dx = 3 delta/4`, that is `0.2387 delta` on
`C`.

### 5.3 Reduced trial (criterion F8)

Before the full computation the verifier was timed on small files with a
generous margin (`delta = 3e-6`):

```text
N = 100:    5050 cell pairs,  5322 boxes,  0.19 s
N = 200:   20100 cell pairs,               0.32 s
```

The cost is linear in the number of cell pairs (V4 costs `O(N)` per node of
`R` thanks to the running minimum), which gives about 20 seconds for the
1280800 cell pairs of `N = 1600`. Observed: 14 seconds, and 12 in the
final form of the verifier. The limit of one hour of F8 was never near.

The reduced file that is kept, `cert/gap_n200.json`, has the margin of rule
F9: with `delta` in units of `1e-9`, the verifier fails at 0, 1100, 1140,
1145, 1150, 1160, 1200, 1240, 1245, 1250, 1255 and passes at 1260 (and
1300). Its claim is `0.140861433457` (`logs/trial_n200.log`).

### 5.4 The margin at N = 1600 (criterion F9)

`logs/margin_search_n1600.log`, `delta` in units of `1e-9`:

```text
90   FAIL   K >= 0 not established on cell (692,1007)
95   FAIL   K >= 0 not established on cell (692,1007)
96   PASS   claim 0.140861866069
97   PASS   claim 0.140861865830
98   PASS   claim 0.140861865592
99   PASS   claim 0.140861865353
100  PASS   claim 0.140861865114        <- rule F9: the smallest multiple of 5 that passes
```

The runs at 96 to 99 are for information: the rule was fixed in Section 1
before any run, and the file kept is the one at 100. The finer value would
add `1e-9` to the claim.

**Why the margin is needed (numerical observation).** At `N = 1600` the
float solution violates its own constraints: the smallest `K` over the
pairs of nodes is `-9.5544e-8`, at the nodes `(733, 987)`, signs
`(0.7290625, 0.8084375)`, and 2905 pairs of nodes have `K < -1e-9`. The
feasibility tolerance of the solver is `1e-7`. The structure note saw the
same number on its finer grids (`K4 = K16 = -9.554e-8`). With `delta = 95`
that pair has `K = -5.4e-10`, so the rejection at 95 is forced, and with
`delta = 96` the verifier passes: on this file the cell bound of Lemma K
loses less than `1e-9`.

At `N = 200` it is the other way round: the node constraints hold to
`2.4e-10` and the margin `1.26e-6` pays for `K` between the nodes.

So, of the `7.17e-8` between the claim and `C_1`:

```text
C_1 - (LP value)/pi          4.78e-8     discretisation of the LP at N = 1600, and C_* < C_1 if the
                                         structure note is right (its extrapolation: 4.53e-8)
margin 0.2387 * 1e-7         2.39e-8     of which about 2.28e-8 is the tolerance of the float solver
rounding to 2^-50, 1e-12     < 1e-12
```

A solve with a tighter tolerance, or node constraints imposed exactly,
could recover about `2e-8`. Not done: rule F9 fixed the recipe in advance.

## 6. Negative controls (criterion F6)

`controls/tamper_gap.py` alters a copy of the certificate in memory, or
builds a small file by hand, and asks the verifier to reject it for the
stated reason (the start of the message is compared). Where the alteration
makes (G) false at a pair of nodes, the script also finds the pair with
code of its own, in exact rationals: the rejection was then forced.

```text
cert/gap_n1600.json   43 controls rejected, 17 with an exact witness of K < 0, 0 failures   logs/tamper_n1600.log
cert/gap_n200.json    43 controls rejected, 13 with an exact witness of K < 0, 0 failures   logs/tamper_n200.log
```

Three files are built by hand so that only one check can reject them:

```text
a = 0;  R = 0 up to 3/10, linear to 1 at 1/2      K >= 0 everywhere, false above the capacity      V4
a = 0;  R = 3/10 from 31/100 on                   true for one hosted sign, false for two           V5
a(1/2) = 0, a(1) = 3/10;  R = 3/10 from 7/20 on   K >= 0 at the corners of the cell, K(7/10, 7/10) = -1/20   V3
```

The others: `a` or `R` raised (everywhere, at one node just past the exact
slack of its tightest pair, by a factor, shifted by one node); `R` not zero
at its first node, not monotone, positive below its first positive node;
`a` and `R` exchanged; `max_depth` 0 or above the cap; `D`, `QX`, `QF`
changed; nodes swapped or moved off `1/2` and `1`; the claim raised by
`1e-9`, by `1e-6`, replaced by `C_1`, by the upper endpoint, lowered to the
old lower endpoint; truncated lists, a float, a boolean, another schema.

A control without a witness shows that the verifier refuses the file, not
that the file violates (G): the verifier is sound, not complete. On the
reduced file this is the case of the two controls marked `[tight]`, where
`K` changes by `1e-8`; on the full file both have the witness
`K(x_733, x_987) = -5.5e-9`.

**An error of the controls, recorded as F6 asks.** Their first version
raised `a` or `R` by `1e-6` at one node. On the reduced file four of them
were accepted. The verifier was right: the margin of that file, `1.26e-6`,
is larger than the perturbation, and nothing shows that the altered files
violate (G). The controls were wrong and were replaced by the ones that
raise a node just past its exact slack, for which a pair of nodes with
`K < 0` exists by construction.

## 7. Seeded exact tests of (G) (criterion F7)

`checks/random_gap_checks.py` evaluates the slack of (G) at rational signs
with exact rationals: the span by the recursion over all predecessors, the
potentials by interpolation of the integers of the file. It does not import
the verifier. Seed 20261223, `logs/random_gap_checks_seed20261223.log`:

```text
$ python -B checks/random_gap_checks.py cert/gap_n1600.json 20261223 50
certificate gap_n1600.json, seed = 20261223
G1  random gaps, 0 to 6 hosted signs                                 20000 gaps, smallest slack +1.008e-07, negative 0
G2  hosted sign at and around the capacity of tight pairs            47880 gaps, smallest slack +2.552e-08, negative 0
G3  K on all pairs of nodes and cell centres (4000 smallest, exact)    4000 gaps, smallest slack +4.456e-09, negative 0
G4  one hosted sign above the capacity                               12567 gaps, smallest slack +9.600e-08, negative 0
G5  two and three hosted signs with R > 0                             6324 gaps, smallest slack +5.957e-02, negative 0
G6  gaps of the certified cyclic word of 204800 labels              153601 gaps, smallest slack +4.448e-08, negative 0
      (G3 scanned 5124801 pairs in floats)
      (G6: at most 4 hosted signs in a gap)
teeth: a raised everywhere by 50e-9 (this violates (G))
  G1  random gaps, 0 to 6 hosted signs                                 20000 gaps, smallest slack +8.303e-10, negative 0
  G2  hosted sign at and around the capacity of tight pairs            47880 gaps, smallest slack -7.448e-08, negative 404
  G3  K on all pairs of nodes and cell centres (4000 smallest, exact)    4000 gaps, smallest slack -9.554e-08, negative 4000
  G4  one hosted sign above the capacity                               12567 gaps, smallest slack -4.000e-09, negative 17
  G5  two and three hosted signs with R > 0                             6324 gaps, smallest slack +5.957e-02, negative 0
  G6  gaps of the certified cyclic word of 204800 labels              153601 gaps, smallest slack -5.552e-08, negative 257
ALL PASSED: no negative slack on the certificate; 4678 negative on the raised copy
```

No negative slack. The smallest one, `4.456e-9`, is at the pair of nodes
`(733, 987)` of Section 5.4: `-9.5544e-8 + 1e-7`.

G6 takes every gap of the certified cyclic word with 204800 labels of the
bracket note (read only), with the signs rounded down to multiples of
`2^-60`: 153601 gaps with up to 4 hosted signs, all with positive slack.
This is the upper side meeting the lower side gap by gap, and it is how an
error of sign or of counting in Proposition G would most likely show.

**Teeth.** With `a` raised everywhere by `5e-8` (half the margin) the same
families find 4678 gaps with negative slack; G1 and G5 find none, so they
would not have seen a violation of that size, and the weight of the test is
on G2, G3, G4 and G6.

`tests/test_gap_certificate.py` (9 tests) covers both files, the isolated
run of the verifier, `pi_upper`, the value `D` by Simpson's rule, the
controls, twelve random nodes raised past their slack, files with lowered
potentials (which must stay accepted) and the exact gaps on the reduced
file.

## 8. Outcome against the criteria of Section 1

| Criterion | Outcome |
|---|---|
| F1 counterexample to a lemma | none in A1 to A10 (Sections 2.4 and 3); the task went on |
| F2 only the exact `PASS` is reported as certified | `0.140861865114` is the claim of the `PASS` of Section 4.3, run with `-I -S`; the float values of Section 5 are labelled as observations |
| F3 whole domain, hypotheses checked | V3 covers `[1/2, 1]^2` by boxes; V4 and V5 with Lemmas V, M, D cover every `m` and every hosted sign; monotonicity and `R_0 = 0` are checked by V2 |
| F4 consistency | claim `< C_1 <` upper endpoint; the controls with the claim at `C_1` and at the upper endpoint are rejected |
| F5 size | `0.140861865114`: at the target `0.1408618`, `2.295e-6` above the lower endpoint |
| F6 controls | all rejected, the unaltered files accepted; one error of the controls themselves recorded in Section 6 |
| F7 random gaps | no negative slack in 244372 exact evaluations |
| F8 cost | estimated 20 s on the reduced trial, observed 14 s (12 s in the final form) |
| F9 margin | `delta = 100e-9`, the smallest multiple of `5e-9` that passes; nothing else was tuned |

## 9. Limits, and where an independent review should press

- The same session wrote the lemmas, the verifier, the controls and the
  tests. Nothing here was reviewed under `RINGMIN_REVIEW_PROTOCOL.md`.
- The bound rests on Lemma S and Proposition G of the structure note,
  which were also unreviewed when this was written, and on the limit
  theorem of the limit note.
- The verifier is sound by the lemmas of Section 3, not complete: a file
  that satisfies (G) can be refused.
- The certificate is the stored file. A rerun of the generator depends on
  the scipy and HiGHS versions at the `1e-9` level; on this machine three
  solves gave the same bytes.
- All runs are local (Windows 11, Python 3.14.3). Hosted CI had not run
  on this branch when this was written. After the push it ran on
  `55a60a7` and succeeded (status block below); it does not run the tests
  or the verifier of this folder, which is outside `testpaths`.

Points to attack, in the order in which an error would cost most:

1. Lemma V, step (ii): that moving `x` up inside its cell either reaches
   the node with the capacity still at most `f_j`, or meets the surface
   `theta = f_j`, and that there `W = K`.
2. Lemma M: that a hosted sign with `R > 0` lies above `f_+`, so that the
   extrema over the nodes from `f_+` on suffice; the halves of `R` in the
   splitting.
3. Lemma K and its integers: the list of cells of `R` for a box (floor and
   ceiling), the cell `(0, f_0]`, the formula for `L_j`.
4. V4: that the admissible `k` are an initial segment that shrinks with
   `i`.
5. Proposition G, Step 1 (the constant 2) and Step 3 (the counting), and
   the corollary of Lemma S for points that are not adjacent backbone
   points.
6. V6: the cell formula, the factor 2 on `a`, `pi_upper`.

**Status on 2026-12-22.** The five limits and the six points above are as
written before the review, apart from one dated phrase in the second
limit and the sentence on hosted CI in the fifth.

- On `main`. `main` was fast-forwarded from `277de06` to `55a60a7` on
  2026-12-22. The 33 files of this folder and of the folder of the
  structure note were added; no existing file changed.
- Independent review of 2026-12-22. A separate read-only session reviewed
  the chain on commit `55a60a7`. This record is taken from its report,
  which was read in the task named in the status paragraph after the
  header. The report and the code of the review are not tracked in this
  repository, and that task ran none of that code again.
- What it did, by its report. It wrote again, from the statements, the
  proofs of Lemma S, of its corollary, of the gap spans, of Proposition G,
  of Lemmas D, M, V, K and of Theorem C: no error, no counterexample. The
  report addresses each of the six points above and finds no error in
  any of them. It read the verifier line by line against the hypotheses
  of Theorem C and derived the integer formula of V3 by hand.
- What it reproduced, by its report, with code of its own that shares
  none with this folder. On `cert/gap_n1600.json`: V3 with the counts of
  Section 4.3 (1280800 cell pairs, 7 subdivided, 1280840 boxes, deepest
  level 2), in exact rationals from the definitions; (K) again by a
  second method, without the tangent plane of Lemma K, with no failure;
  V4 on all 3354059673 triples of nodes; V5 with the same `D_end` and
  `S_int`; the values `D(a, R) = 0.442530600614813546...` and
  `D(a, R)/pi = 0.140861865114545826...`, with `pi` from another formula.
  It found no negative slack of (G) in 244161 exact evaluations, and no
  accepted file that violates (G) among 700 small certificates at the
  edge of acceptance. The verifier rejected seven altered files of the
  review, each with an exact witness. It ran again the commands of
  Section 11, except the two runs of the generator and the search of the
  margin, and the tests of the folder, with the lines of the logs, and
  found the sixteen hashes of Section 11 equal to the files of the
  commit.
- Not covered by that review: the limit theorem of the limit note
  (existence of `E`, `C_* = E/pi`), on which the bound depends like both
  endpoints of the ledger, except the left inequality of (6), which it
  checked again; the upper endpoint `0.140862974434`; `C_1` and
  Proposition S of the structure note; whether the stored potentials are
  optimal; the generator, the linear program, the search of the margin
  and the numbers of Section 5, which are not part of the proof; the
  correctness of the Python interpreter.
- Same model. The session that reviewed and the session that wrote this
  note are sessions of the same AI model. Proofs written again, separate
  code and a second method for (K) lower the risk of a common error and
  do not remove it. No human or external referee has read the chain.
- It is not the review of `RINGMIN_REVIEW_PROTOCOL.md`. Its registry was
  not read or updated, and no review under that protocol is recorded for
  this note in this repository. The first limit above stands in that
  sense.
- Applied here from the remarks of the review: the distance of `pi_upper`
  from `pi` in Section 4.2 (`2.3e-45`; "within `1e-20`" was true and
  loose), the sentence on hosted CI above, and the reference to the limit
  note in Section 2.1. Not applied: the review notes that the verifier is
  prudent beyond need in two cases (with `R` identically zero it still
  asks `S_int >= 2 D_end`; some small files one unit past the edge of
  acceptance are refused with no violation of (G) found). That is the
  third limit above, in the safe direction; the verifier is not edited.
- Hosted CI. Two runs of the workflow `CI` exist for `55a60a7`, one for
  the push of the branch and one for the push to `main`, both with
  conclusion `success` (read on 2026-12-22). They run the suite of the
  repository and its verifiers, not the tests or the verifier of this
  folder.
- The verifier requires `claim > 0.140859570128` (V7) and its text calls
  that number the certified lower endpoint of the ledger. It is the
  endpoint until 2026-12-22. The verifier is not edited, so that the
  hashes of Section 11 stay valid.

## 10. Not done

As written before the review and before the ledger task. Since
2026-12-22 the first point is superseded for the ledger and for
`CURRENT_STATUS.md` (status paragraph after the header), and the review
of Section 9 wrote a second implementation, which is not tracked in this
repository.

- The ledger, `CURRENT_STATUS.md` and the roadmap are untouched: the bound
  is not registered anywhere but here.
- No finer grid (`N = 3200`), no tighter or exact solve of the linear
  program, no non-uniform grid. Each could add at most a few `1e-8`.
- No second, independent implementation of the verifier.
- Nothing on whether the optimum of the dual equals `C_*`, nor on
  `C_* < C_1`.
- No manuscript or submitted package is affected.

## 11. Layout and reproduction

```text
NOTE.md                               this note; the dossier is Section 12
cert/verify_gap_certificate.py        the exact verifier (standard library only)
cert/gap_n1600.json                   the certificate: C_* >= 0.140861865114
cert/gap_n200.json                    reduced certificate (Section 5.3; used by the tests)
generate/make_gap_certificate.py      float LP and rounding (numpy, scipy); not part of the proof
controls/tamper_gap.py                negative controls (Section 6)
checks/adversarial_checks.py          exact tests of the lemmas (Sections 2.4 and 3)
checks/random_gap_checks.py           exact tests of (G) on a certificate (Section 7)
tests/test_gap_certificate.py         pytest
logs/                                 outputs of the recorded runs
```

`checks/random_gap_checks.py` reads
`research/cstar_bracket_2026-12/upper/cert/cyclic_n204800.json`; nothing
outside this folder is written.

Environment: Windows 11, Python 3.14.3; numpy 2.4.3 and scipy 1.17.1
(HiGHS) for the generator only; pytest 9.0.2. Run from
`research/cstar_gap_certificate_2026-12/`; each line was run as shown, with
the output written to the log on the right (carriage returns removed; in
the logs each run ends with its exit code).

```text
python -I -S cert/verify_gap_certificate.py --quiet cert/gap_n1600.json           12 s    logs/verify_n1600.log
python -B generate/make_gap_certificate.py 1600 100 cert/gap_n1600.json          245 s    logs/generate_n1600.log
python -B generate/make_gap_certificate.py 200 1260 cert/gap_n200.json             2 s    logs/trial_n200.log
python -I -S cert/verify_gap_certificate.py --quiet cert/gap_n200.json           0.3 s    logs/trial_n200.log
python -I -B controls/tamper_gap.py cert/gap_n1600.json                          193 s    logs/tamper_n1600.log
python -I -B controls/tamper_gap.py cert/gap_n200.json                             4 s    logs/tamper_n200.log
python -B checks/adversarial_checks.py 20261222                                   13 s    logs/adversarial_checks_seed20261222.log
python -B checks/random_gap_checks.py cert/gap_n1600.json 20261223 50             38 s    logs/random_gap_checks_seed20261223.log
the verifier on seven files, delta = 90, 95, 96, ..., 100 (commands in the log)   78 s    logs/margin_search_n1600.log
```

Times are wall-clock. The runs were started together in four groups, so
the times are upper bounds; alone, the verifier takes 11 seconds on the
full file. Without `--quiet` it also prints its progress on the standard
error stream. The two seeded scripts print their seed; the generator uses
no random numbers.

Every log comes from the final form of the code, after the cleanup pass of
Section 12.2. The two certificates produced then are identical, byte for
byte, to the ones produced before it; the full one has come out of three
separate solves of the linear program (234 s, 320 s, 243 s). The LP
solution may differ at the `1e-9` level with another scipy.

Repository checks on this branch, 2026-12-22, from the repository root:

```text
python -B -m pytest -p no:cacheprovider -o addopts="" -q                                                149 passed, 6 skipped, 4 subtests passed (73 s)
python -B -m pytest -p no:cacheprovider -o addopts="" -q research/cstar_gap_certificate_2026-12/tests   9 passed (23 s)
whitespace check of the new files (script)                                                              no trailing blanks, no tabs, no carriage returns, final newline
git status --short                                                                                      ?? research/cstar_gap_certificate_2026-12/
```

The first line is the suite of the repository, unchanged from the base
commit: the folder is outside `testpaths`, so its tests run only when named.

`sha256` of the files as stored by git (LF line ends):

```text
2046f05a35ff747d8fe58072c646ea1d6ab652e42ff9b11f9a5ffcff563ded26  cert/verify_gap_certificate.py
1591348a0fdf3ed21607cdfda6c7ca5c01499f7a7a11183fcb255b6f4e1fe128  cert/gap_n1600.json
8e3930da25a7ecf5a456fcec512d78a078434fb1607b02a8761780bad098119d  cert/gap_n200.json
e57c8e0462caae3e6b3de80bdaaa662b8e6ae906d135beda9f740a536c327140  generate/make_gap_certificate.py
2402e4a8d60097885d426710ee0ca3b99eade623c0998ea8fbeea8514253acc4  controls/tamper_gap.py
d36dd88e9955cf42883d9c3c573cd2e3d795b0c31e89b857b3670adccdbc9511  checks/adversarial_checks.py
f7900e6370bd243c5f50e0c825e76a34683396f8ab4969d6dc99e09fcc59b75b  checks/random_gap_checks.py
44447d5e2bf7a9d6e0fa524afee6f023dea5c3229a61ad438bb8dbd21e5e9236  tests/test_gap_certificate.py
047a45506bffc8f8c071bc01dba21428327e59a760166fc4a7ebe4e614a2e6d7  logs/adversarial_checks_seed20261222.log
f8761f82839cceacee29bffe9af4317840ece2e30f6b52421de64f8943d37231  logs/generate_n1600.log
53a7413946f45899bb75119c62df4238a2c6c59b6c0cc9f20730da0f2a4e4f1e  logs/margin_search_n1600.log
8a0c70302631de3271839839fd855ad31d95ee98b2faebf94b5d492ae8345c97  logs/random_gap_checks_seed20261223.log
88d0239715a173d60f35d99c3c4c0703d84a75585f242855fded916a637b402e  logs/tamper_n1600.log
0b8ea88eac239bb0e205a62c24cbc30b660fa419c168721ea82771ea8d5d6004  logs/tamper_n200.log
dad04b9c5fe5845d1a9ac32105fa9c0694919fa24cac5174d76681dee172c92c  logs/trial_n200.log
5157605ddb1359fe966dcaac89c31c755833e5279fa463ef54eb9aaccfed9c3e  logs/verify_n1600.log
```

## 12. Dossier

### 12.1 Status

```text
task         turn the float bound of the structure note, Section 6.2, into a certified lower bound:
             rational potentials (a, R) and an exact verifier of (G)
mode         STRICT
state        READY_FOR_REVIEW
scope        new files under research/cstar_gap_certificate_2026-12/ only
protected    manuscripts, submitted packages, tags, knowledge/, PROJECT_KNOWLEDGE.md, CURRENT_STATUS.md,
             research/NEXT_RESEARCH_STEPS.md, existing certificates and verifiers,
             research/cstar_structure_2026-12/: none changed
integration  by the instruction of this task, the branch is committed and pushed only on the author's
             explicit yes; nothing goes to main; the bound is not entered in the ledger
after        2026-12-22: on main at 55a60a7; independent read-only review of the same day (Section 9);
             the bound entered in the ledger by ops/TASK-20261222__cstar_gap_lower_endpoint/, which also
             made the status update of the header; the lines above describe the task of this note
```

Gates: adversarial reading without a counterexample (met, Section 2);
failure criteria written before the computation (met, Section 1); exact
verifier `PASS` on the whole domain (met, Section 4); negative controls and
seeded tests (met, Sections 6 and 7); pytest and whitespace (met, Section
11). Not met by design: independent review.

### 12.2 Log

In order, 2026-12-21 and 2026-12-22. Failed attempts are kept.

1. Worktree and branch from `8054de5`. Read `AGENTS.md`,
   `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`, the structure note, the
   December 18 note (Theorem 5, its verifier and controls), the bracket
   note (Section 3), the limit note (Sections 1 and 2).
2. Step 0. Proofs of Lemma S, of its corollary and of Proposition G
   written again; `checks/adversarial_checks.py` written and run: no
   counterexample.
3. Section 1 written.
4. Lemmas D, M, V, K. Lemma M replaces the test of the four-term maximum
   for two hosted signs that the task suggested; Lemma V replaces a
   subdivision in three variables above the capacity by a test at the
   nodes.
5. Verifier written. Reduced trials at `N = 100` and `N = 200` with
   `delta = 3e-6`: `PASS`; estimate of 20 seconds for the full run.
6. Margin at `N = 200`: every `delta` up to `1.2e-6` failed. Not an error:
   the float solution has `K = -1.24e-6` between its nodes. `1255` fails,
   `1260` passes.
7. First version of the controls: four accepted on the reduced file. The
   controls were wrong (Section 6) and were replaced.
8. LP at `N = 1600` (234 s). Margin search: 90 and 95 fail, 96 to 100
   pass; `delta = 100e-9` by rule F9. Verifier `PASS`, claim
   `0.140861865114`.
9. First version of the tests of (G): G3 looked only at the centres of the
   cells, and a pytest test that expected G3 to see a raised potential
   failed. The expectation was wrong: the tightest points are a node
   against the middle of a cell. G3 now takes all pairs of nodes and
   centres. The verifier was not touched.
10. Diagnostic on the LP solution: it violates its own node constraints by
    up to `9.5544e-8` (Section 5.4).
11. Cleanup pass on the six code files, from four read-only reviews (reuse,
    simplification, efficiency, level of the fix). Verifier: V4 loops over
    the nodes of the file, the running minimum comes from
    `itertools.accumulate`, the two messages of the inner loops are built
    only on failure (14 s to 12 s), the old endpoint is typed once.
    Generator: floors through `math.floor`, the grids built once, `QF` and
    the nodes of `R` derived from `9/25`. Controls: the expected reason is
    compared with the start of the message instead of a substring that two
    checks could share; the hand-built files come from one helper; the
    slack rule is shared with the tests. Checks: G3 keeps its 4000 smallest
    values with a heap instead of sorting 5.1 million tuples; a parameter
    that was never passed and two implied assertions removed. Tests: the families come from `run`; constants derived from
    the verifier. Left alone on purpose: the four unrolled corner lines of
    V3; the endpoint `0.140859570128` typed again in the controls, so that
    a wrong constant in the verifier would be caught; the code repeated
    between verifier, generator and checks, which is what makes them
    independent. No decision of the verifier, no line of a `PASS` and no
    seeded stream changed; both certificates came out identical.
12. Final runs of Section 11, all on the final code.
13. 2026-12-22, after the task of this note, by
    `ops/TASK-20261222__cstar_gap_lower_endpoint/`: the status update
    listed in the header. Three corrections from the review of Section 9:
    in Section 2.1 the limit theorem is referred to the sections of the
    limit note that prove it, not only to its Section 1; in Section 4.2
    "within `1e-20`" becomes "`2.3e-45` above"; in Section 9 the
    sentence on hosted CI says what ran after the push. No proof,
    certificate, verifier, script, test or log was changed.

### 12.3 Evidence

| Run | Result | What it checks | Coupling |
|---|---|---|---|
| verifier on `cert/gap_n1600.json`, `-I -S` | `PASS`, claim `0.140861865114` | (G) for the stored `(a, R)` through V2 to V5; the value through V6 | independent of the generator; standard library only |
| verifier on `cert/gap_n200.json` | `PASS`, claim `0.140861433457` | the same, reduced file | as above |
| `controls/tamper_gap.py`, both files | 43 of 43 rejected for the stated reason; 17 and 13 exact witnesses; unaltered files accepted | that the verifier refuses altered files | calls the verifier; the witness search is separate code |
| `checks/adversarial_checks.py`, seed 20261222 | `ALL PASSED` | Lemma S, corollary, gap spans, Proposition G (steps 1 and 3), Lemmas D, M, V, K on random rational instances | independent of verifier, generator and certificate |
| `checks/random_gap_checks.py`, seed 20261223 | no negative slack in 244372 exact gaps; 4678 negative on the raised copy | (G) itself on the stored potentials, including the gaps of a certified word | reads the certificate; does not import the verifier |
| `tests/test_gap_certificate.py` | 9 passed | the points above, on both files | uses verifier, controls, checks |
| repository suite | 149 passed, 6 skipped, 4 subtests passed | nothing of this folder; shows that the base is unchanged | - |
| regeneration of both certificates | identical bytes | that the stored files are the output of the stored generator on this machine | generator only |

All runs are local, in this task, on the final files. Not run: hosted CI
(the branch was not pushed when this was written); `verify.py` and
`verify_global_brackets.py` of the repository (nothing they read was
touched); the paper build.

What the runs do not show: that the lemmas of Sections 2 and 3 are right.
They are proved by hand above, and tested, by the session that wrote the
verifier.

## 13. Next atomic task (one)

Independent review, under `RINGMIN_REVIEW_PROTOCOL.md`, of the chain behind
`C_* >= 0.140861865114`: Lemma S, its corollary and Proposition G
(structure note, Sections 2 and 6.1), Lemmas D, M, V, K and Theorem C
(Section 3 here), and the verifier with a rerun of Sections 4, 6 and 7.
Outcome: whether `0.140861865114` may replace `0.140859570128` as the lower
endpoint of the ledger.

Status on 2026-12-22. The replacement was made on 2026-12-22, after the
independent review recorded in Section 9, which is not the review under
the protocol. That review is still open for this chain. The one next task
of the repository is the one of `CURRENT_STATUS.md`.
