# Narrowing the certified brackets for C_* and C_2

```text
run_on=2026-12-19
base=fable/cstar-2026-12 @ 7803f90 (itself on main @ 4e02eb5)
mode=STRICT (mathematical claims and certificates)
state=merged into main at 190436f (2026-12-20); author-internal; adversarial review of 2026-12-20 (Section 8); no review under RINGMIN_REVIEW_PROTOCOL.md
scope=new files under research/cstar_bracket_2026-12/ only
status_updated=2026-12-20 (this header, the paragraph "Status on 2026-12-20", one status phrase in the table of Section 0, and Section 8; proofs, certificates, verifiers and logs unchanged)
```

No manuscript, submitted package, tag, ledger, status file or roadmap was
changed. Both papers are under review; nothing here enters them. As in
`research/fable_cstar_2026-12/NOTE.md` (below: the *December 18 note*), the
dossier of `AGENTS.md` Section 6 is folded into this note.

Status on 2026-12-20. The paragraph above describes the run of 2026-12-19.
This folder is on `main` since `190436f`, the commit that added it. The
ledger entry is "Second-neighbour and cyclic-word certificates: narrower
endpoints (December 2026 notes)" of
`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`; the task that wrote it is
`ops/TASK-20261220__cstar_bracket_integration/`. Section 8 records the
adversarial review of 2026-12-20 and what it does not cover.

## 0. Result

```text
C_*   before   0.140839831359 <= C_* <  0.140958576058     width 1.187e-4
      after    0.140859570128 <= C_* <= 0.140862974434     width 3.40e-6

C_2   before   0.088183442492 <= C_2 <  0.088581212993     width 3.978e-4
      after    0.088410198598 <= C_2 <= 0.088425558243     width 1.536e-5
```

The "before" line of `C_*` has the lower endpoint of the December 18 note
and the upper endpoint of the ledger; that of `C_2` has the two ledger
endpoints, the lower one being `(434 + 4 sqrt 2)/(1587 pi)`.

| Claim | Class |
|---|---|
| Theorem U (Section 2) and Theorem Q (Section 5) | exact theorems, author-internal |
| Premise (C) of Theorem U for the placements built from the stored words (four for `p = 1`, two for `p = 2`) | computer-certified finite results (exact integers) |
| Inequality (D) of the December 18 note for the two stored pairs `(phi, h)`, on all `192^3` cells each | computer-certified finite results (exact integers) |
| `C_* <= 0.140862974434` | proved corollary of Theorem U, of the certified check and of the limit theorem of `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md` |
| `C_* >= 0.140859570128` | proved corollary of Theorem 5 of the December 18 note (author-internal; adversarial review of 2026-12-20, Section 8), of the certified check and of the same limit theorem |
| `0.088410198598 <= C_2 <= 0.088425558243` | conditional claim: Theorems Q and U and the certified checks give the two inequalities for `liminf b_n^(2)/n`; their reading as bounds on `C_2` needs the radius-profile limit of the Paper II journal draft, like the ledger endpoints of `C_2` |
| Finite-size law `B_n = nE + phi(1)/2`, the estimates of `C_*` and `C_2`, every float LP value and every search score | numerical observations |

The upper endpoints do not depend on the December 18 note. The lower
endpoints do: they are new certificates for inequality (D) of its Theorem 5,
checked by its verifier.

## 1. Reproduction of the December 18 result

The result of the December 18 note was treated as a hypothesis and rerun
before anything was built on it.

| Check | Outcome |
|---|---|
| `verify_m2_certificate.py` on `m2_s0_2over5_k128_d3.json` | PASS, same counts and same claim `0.140839831359` |
| the same with `--paranoid` | PASS, same counts |
| `tamper_controls.py` | 31 negative controls rejected, unaltered file accepted |
| `g0_reformulation_check.py` | `GOAL0 PASS`, same figures as the recorded log |
| proofs of Lemma 4, Theorem 5 and Lemma 6, and the integer formulas of the verifier (scaling of `P0` and `P1`, the fast path, the integral, the bound on pi) | reread line by line; no error found |

One discrepancy of form: the recorded `sha256` of that certificate
(`25a9937e...`) is the hash of the file as stored by git. A checkout with
`core.autocrlf=true` adds carriage returns and gives another hash
(`9e0a2ba4...`); `git show HEAD:<path> | sha256sum` gives the recorded one.

The rereading was done by the same kind of agent that wrote the December 18
note. It is not an independent review.

## 2. Upper side: cyclic placements

### 2.1 The theorem

Fix `p` in `{1, 2}`. Let `b_n^(p)` be the least span of a line placement of
the marks `(i/n)^p`, `i = 1, ..., n`, under the constraint
`|x_i - x_j| >= sqrt(a_i a_j)`. For `p = 1` this is `b_n` of the limit note,
with `E = lim b_n/n` and `C_* = E/pi`.

**Theorem U.** Let `n >= 2`, `a_i = (i/n)^p`, let `B >= 1` be real and let
`x_1, ..., x_n` in `[0, B)` satisfy

```text
(C)   min( |x_i - x_j| , B - |x_i - x_j| ) >= sqrt( a_i a_j )
      for all 1 <= i < j <= n.
```

Then `b_{nq}^(p) < qB` for every integer `q >= 1`, so
`liminf_N b_N^(p)/N <= B/n`. For `p = 1`, `E <= B/n` and `C_* <= B/(pi n)`.

*Proof.* Fix `q` and put `N = nq`. For `1 <= i <= n` and `0 <= m < q` let
`y_{i,m} = x_i + mB`, a point carrying the mark `a_i`. These `N` points are
a feasible line placement of the multiset with `q` copies of each mark:

- same `i`, `m != m'`: the distance is `|m - m'| B >= B >= 1 >= a_i`, and
  `a_i = sqrt(a_i a_i)` is the required distance;
- `i != j`, same `m`: the distance is `|x_i - x_j| >= sqrt(a_i a_j)` by (C);
- `i != j`, `m != m'`: with `d = x_i - x_j` in `(-B, B)` the distance is
  `|d + (m - m') B| >= |m - m'| B - |d| >= B - |d| >= sqrt(a_i a_j)` by (C).

All points lie in `[0, qB)`, so the span is below `qB`. List the points in
nondecreasing order of mark. The `j`-th one (`1 <= j <= N`) has mark
`(ceil(j/q)/n)^p >= (j/N)^p`. Replace its mark by `(j/N)^p`. No mark
increased, so no required distance increased, and the same points are a
feasible placement of the marks `(j/N)^p`, `j = 1, ..., N`. Hence
`b_N^(p) < qB`, that is `b_{nq}^(p)/(nq) < B/n` for every `q`. For `p = 1`
the limit `E = lim b_N/N` exists, so `E <= B/n`. ∎

Remarks. (i) Without the existence of the limit, the right inequality of (6)
in the limit note, `R^*(N)/N^2 <= (b_N + 1)/(pi N)`, still gives
`liminf R^*(N)/N^2 <= B/(pi n)` for `p = 1`.
(ii) A line placement of span `S` closed by an arc of length 1 satisfies (C)
with `B = S + 1`. The bound `(b_n + 1)/n` behind the previous upper
endpoints is this special case, so Theorem U can only improve on it.
(iii) (C) implies `B >= 1` when `n >= 2` (the two arcs between the labels
`n - 1` and `n`); it is kept as a hypothesis because the verifier checks it
directly.

### 2.2 Certificate and verifier

A certificate (`upper/cert/*.json`, schema `ringmin-cstar-cyclic-v1`) holds
`n`, `power` (the `p` above), an integer `scale`, a cyclic word `order` (a
cyclic order of the labels `1..n`; the label `i` is the mark `(i/n)^p`) and
a claimed decimal upper bound. `upper/verify_cyclic_certificate.py`
(standard library, `python -I -S`) does two separate things.

*Building.* With `D = n * scale` and integer weights
`W(i,j) = ceil(D sqrt(a_i a_j))` (`ceil(scale sqrt(ij))` for `p = 1`,
`ceil(scale ij/n)` for `p = 2`) it runs `X_k = max_{l<k} (X_l + W)` along
three periods of the word and takes the coordinates `P` of the second period
and `L` = the largest growth from the second period to the third. This step
is not trusted: the next one would reject wrong integers.

*Proving.* For these integers it checks

```text
V3  0 <= P_0 < P_1 < ... < P_{n-1} < L   and   L >= D
V4  on both arcs of every pair, (C) with x = P/D and B = L/D, as
       p = 1:   n^2 arc^2 >= i j D^2          p = 2:   n^2 arc >= i j D
V5  L / (pi_lower n D) <= claim      (Machin series, rational)
```

after V1, V2 (types, sizes, `power` in `{1,2}`, `order` a permutation of
`1..n`).

**Lemma W (arcs that need no test).** Let the coordinates increase along the
stored order. An arc of length at least `D` satisfies V4. For a fixed index
`k` the forward arcs `P_l - P_k`, `l > k`, increase with `l`, so those below
`D` are `l = k+1, ..., k+r` for some `r >= 0`. The backward arcs
`L - P_l + P_k`, `k < l`, increase when `l` decreases and when `k`
increases, so for each `k` those below `D` are `l = n-1, n-2, ...` down to
some index, and there are none for `k` or any later index once
`L - P_{n-1} + P_k >= D`.

*Proof.* `ij <= n^2` gives `ij D^2 <= n^2 D^2 <= n^2 arc^2` and
`ij D <= n^2 D <= n^2 arc` when `arc >= D`. The rest is the monotonicity of
`P`. ∎

The default mode examines exactly the arcs below `D`; `--all-pairs` examines
both arcs of all `n(n-1)/2` pairs. The two modes agree on the four
certificates with `n <= 12800` (table below). For `n = 204800` only the
default mode was run: all pairs would be `4.2e10` integer tests.

Negative controls (`controls/tamper_cyclic.py`, logs `logs/tamper_*.log`),
for a certificate of either power:

- 25 or 26 alterations of the file (claim lowered by `1e-9`, repeated or
  missing labels, another word with the same claim, the largest label
  dropped, wrong types and sizes, `power` missing or changed, schema,
  duplicate key): all rejected;
- 16 false placements handed to the proving step (circumference lowered, a
  point moved by 2 units towards a tight neighbour, the last point pushed
  against the seam so that only a backward arc fails, labels exchanged with
  coordinates kept, unsorted or equal coordinates, all lengths halved): all
  rejected; a rotated copy of the built placement: accepted;
- for each power, two hand-made placements of six marks, the one respecting
  only neighbouring pairs being rejected, and 4000 random small placements
  judged by both modes and by a dense rational oracle: no unsound accept, no
  missed valid placement, no disagreement between the modes.

### 2.3 The words (search, untrusted)

`upper/cyc_search.cjs` is a float local search on cyclic words. It keeps the
increments of the periodic recursion in a doubly linked list and
re-evaluates a move locally (exchange of two labels, or removal of a label
and reinsertion elsewhere): all weights are at most 1, so a predecessor at
distance 1 or more constrains nothing, and once a stretch of increments of
total length 1 is unchanged everything after it is unchanged. Between 0.5
and 4 million proposals per second, depending on `n`.

1. The line witness `paper_assets/line_upper/certificates/p1_n01600.json` is
   read as a cyclic word and annealed (`4e8` proposals).
2. The result is replicated 8 times around the circle, the copy with shift
   `r` carrying the labels `8i - r`, and improved by plain descent (`4e8`
   proposals): a word of `12800` labels.
3. That word is replicated 16 times and improved by descent (`1e9`
   proposals): a word of `204800` labels.

Replication is the construction in the proof of Theorem U with the
relabelling made explicit. It costs little because the marks of the copies
differ by less than `1/n`.

| File | `p` | `n` | certified upper bound | `--all-pairs` |
|---|---:|---:|---:|---|
| `cyclic_n03200_seam_repair.json` | 1 | 3200 | 0.140944565714 | same verdict |
| `cyclic_n01600.json` | 1 | 1600 | 0.140950405479 | same verdict |
| `cyclic_n12800.json` | 1 | 12800 | 0.140873326047 | same verdict |
| `cyclic_n204800.json` | 1 | 204800 | 0.140862974434 | not run |
| `c2_cyclic_n12800.json` | 2 | 12800 | 0.088435457442 | same verdict |
| `c2_cyclic_n204800.json` | 2 | 204800 | 0.088425558243 | not run |

The first row is the closure named in Section 6(c) of the December 18 note
(the `n = 3200` line witness closed and repaired at the seam by
`explore/seam_search.py`, there a float value `0.1409446`), now certified.
A searched word of half that size already does about as well.

### 2.4 Why large n (numerical observation)

Annealed words for `p = 1` have circumferences

```text
n      200         400          800          1600
B_n    88.950063   177.456048   354.468788   708.494013      (logs/cyc_search_n0*.log)
```

Successive differences give `0.442530`, `0.442532`, `0.442531` per mark, and
`B_n - 0.442531 n` stays between `0.4436` and `0.4445`. The dual function of
the lower certificate has `phi(1)/2 = 0.4425`. An Euler-Maclaurin correction
predicts this: the marks `i/n` are the upper ends of the cells
`((i-1)/n, i/n]`, so a sum over them exceeds `n` times the integral by half
the value of the summand at 1, and the summand is the charge
`phi(sqrt(a))` of the mark `a`:

```text
B_n  ~  n E + phi(1)/2 ,        B_n/(pi n)  ~  C_* + 0.141/n .
```

At `n = 3200` the excess is `4.4e-5`, at `n = 204800` it is `6.9e-7`. The
previous endpoint paid `1/(pi n) = 9.9e-5` for the closing gap. The law is
an observation; no certificate uses it.

## 3. Lower side for C_*: same theorem, deeper subdivision, lower cutoff

No new theorem. The certificate proves inequality (D) of the December 18
note for a new pair `(phi, h)` and is read by the unchanged verifier
`research/fable_cstar_2026-12/cert/verify_m2_certificate.py`. Theorem 5
holds for every cutoff `s_0` in `(0,1)`; the verifier takes `s_0 = N_0/Q`
from the file.

The generator changed. `lower/generate_m2_cuts.py` solves the same linear
program by cutting planes: it keeps the nodal rows, solves, evaluates every
row of the target depth with the current solution, adds the six most
violated rows of each cell, and repeats until no row is violated by more
than `2e-10`, or until the largest violation is below the feasibility
tolerance of the solver (`1e-7`) and no longer halves. The final rounding
lowers `phi` uniformly by a margin plus the amount that the corner test of
the verifier still needs on the float solution (here `6.5e-13` in all). Four
to six rounds suffice, and dyadic depth 6, the cap of the verifier, costs
about ten minutes. It imports helper functions from the December 18
generator and shares nothing with the verifier.

A first version lowered `phi` by the largest violation of a row instead
(`9.1e-9` at the stopping point). Its certificate was valid, with claim
`0.140859567648`, accepted in both modes, but not tight, and one of the 31
negative controls of the December 18 note, `phi raised everywhere by 1e-9`,
was accepted. That acceptance was correct: the violated rows sat on leaves
that pass through `P1` (for the same float solution the new rule needs
`2e-14`), the file with `phi` raised by `8.9e-9` was still accepted and the
one raised by `9.3e-9` was rejected. The control assumes a tight
certificate. The lowering rule was changed to the one above, the certificate
regenerated, and the 31 controls rerun on it (below).

Two findings:

1. Depth. At `s_0 = 2/5` the December 18 note estimated the limit of its
   relaxation at `0.140855` from depths 2 and 3. Depths 5 and 6 confirm it.
2. Cutoff. The scan of Section 6 of that note, at depth 2, put the best
   cutoff at `s_0 = 2/5`. With depth 5 or 6 the best cutoff is lower: the
   coarse subdivision was penalising the cutoffs whose kink surface is
   larger.

| `s_0` | `k = 128`, depth 5 | `k = 192`, depth 6 |
|---:|---:|---:|
| 0.33 | 0.14059456 | |
| 0.34 | 0.14069868 | |
| 0.35 | 0.14077649 | |
| 0.36 | 0.14082777 | |
| 0.375 | | 0.14085941 |
| 0.38 | 0.14085506 | **0.14085957** |
| 0.385 | | 0.14085951 |
| 0.39 | 0.14085535 | 0.14085906 |
| 0.395 | 0.14085424 | |
| 0.40 | 0.14085156 | 0.14085462 |
| 0.405 | 0.14084705 | |
| 0.41 | 0.14084059 | |

Only the entry in bold is a certificate kept in this folder. The entries of
the last column at `0.385`, `0.39` and `0.40` were also accepted by the
verifier, in its default mode, and their files were not kept; the entry at
`0.375` and the middle column are values printed by the generator. All
entries except the bold one come from earlier versions of the generator.

Below `sqrt(2) - 1 = 0.4142` Lemma 4 is a lossy bound (Remark 7 of the
December 18 note): lowering the cutoff charges more marks and loses more to
edges of lag 3. The balance is best near `s_0 = 0.38`.

Certificate: `lower/m2_s0_19over50_k192_d6.json`, `s_0 = 19/50`, `k = 192`,
depth 6, `D = 2^46`.

```text
PASS lower/m2_s0_19over50_k192_d6.json
  s0 = 19/50, k = 192, max_depth = 6
  cells 7077888 = fast-P0 6954440 + P0 0 + P1 117834 + subdivided 5614; boxes 1964016, deepest level 6
  J = int 2 s phi ds          >= 0.442523390703558
  J / pi_upper                >= 0.140859570128514
  claim (lower bound on C_*)   = 0.140859570128000
```

**Corollary L.** `C_* >= 0.140859570128`.

Also run on this file: the verifier with `--paranoid` (no fast path,
`logs/verify_lower_paranoid.log`): PASS, the 6954440 cells of the fast path
now passing through `P0`; the 31 negative controls of the December 18 note
(`logs/tamper_controls_lower.log`): all rejected, the unaltered file
accepted.

## 4. Where C_* sits now (heuristic)

The two certified endpoints are `3.40e-6` apart. The cyclic words
extrapolate (Section 2.4) to `0.442531/pi = 0.140862`, and the polished
word of `204800` labels sits `3e-7` above what the law predicts for that
value. Words found by search are upper bounds with an unknown optimisation
gap, so this extrapolation is not a floor.

**Estimate (heuristic):** `C_*` lies in `[0.1408596, 0.140862]`; the left
end is the certified one.

Two unrelated methods now meet within `3.5e-6`. That is also evidence that
neither has a gross error: a wrong lower theorem would have no reason to
stop just below the constructions.

## 5. The quadratic profile: C_2 (conditional)

The marks are `(i/n)^2`, with signs `i/n`. `C_2` is the constant of radii
`i^2`: by Theorem 3.2 and Corollary 5.2 of the Paper II journal draft
(indexed in `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`, entry "Radius-profile
limit, certified endpoints and explicit rate"), `E_2 = lim b_n^(2)/n` exists
and `C_2 = E_2/pi`. That manuscript is under review. The bounds on `C_2`
below are conditional on it, exactly as the ledger endpoints of `C_2`; the
inequalities for `liminf b_n^(2)/n` are not.

**Theorem Q.** Let `phi: [s_0,1] -> R` be continuous and `h: [s_0,1]^2 -> R`
bounded, satisfying (D) of the December 18 note:

```text
(D)   max( s u, t u - s t ) + h(s,u) - h(t,s) >= phi(u)
      for all t, s, u in [s_0, 1].
```

Then `liminf_n b_n^(2)/n >= J_2 := int_{s_0}^{1} phi(s) ds`.

*Proof.* Lemma 4 of the December 18 note holds for every word of signs: if
`r_1, ..., r_M` are the signs `>= s_0` of a word `w`, in the order of `w`,
then `ell(w) >= r_1 r_2 + sum_{p=3}^{M} psi(r_{p-2}, r_{p-1}, r_p)` with
`psi(t,s,u) = max(su, tu - st)`. Let `w` be an optimal order of the marks
`(i/n)^2`; its signs are `i/n`. Summing (D) at `(r_{p-2}, r_{p-1}, r_p)`,

```text
b_n^(2) >= sum_{p=3}^{M} phi(r_p) + h(r_1, r_2) - h(r_{M-1}, r_M)
        >= sum_{i : i/n >= s_0} phi(i/n) - 2 sup|phi| - osc(h),
```

and for `M < 3` the last line is at most `0 <= b_n^(2)`. Divide by `n`: the
sum is a Riemann sum of the continuous function `phi` on `[s_0, 1]`. ∎

This is the proof of Theorem 5 with one change: the signs `i/n` are
equally spaced, where the signs `sqrt(i/n)` had density `2s`. The
December 18 note states it without a certificate (its Section 6).

**Lower certificate.** `lower/generate_m2_cuts.py --profile 2` maximises
`int phi ds` under the same rows. `lower/verify_quadratic_claim.py`
(standard library) loads the December 18 verifier from its file, lets it
prove (D) (its checks V1 to V3, which do not read the claim), and replaces
its two checks about `C_*` by one: `J_2` computed exactly by the trapezoid
rule and `claim_quadratic * pi_upper <= J_2`. To make the two `C_*` checks
vacuous it passes a copy of the data whose `claim` is `1e-12` and sets the
constant `THRESHOLD` of its private copy of that module to 0.

Float scan of the cutoff (`k = 128`, depth 5, values printed by the
generator): `0.30: 0.08787905`, `0.32: 0.08819494`, `0.34: 0.08836881`,
`0.36: 0.08840263`, `0.38: 0.08836587`, `0.40: 0.08827452`.
At `k = 192`, depth 6, three runs of an earlier version of the generator,
stopped before convergence, had LP values `0.0884071` (`s_0 = 0.35`),
`0.0884071` (`0.36`) and `0.0883937` (`0.37`); the cutoff `71/200 = 0.355`
was chosen by interpolation.

Certificate: `lower/c2_m2_s0_71over200_k192_d6.json`.

```text
PASS lower/c2_m2_s0_71over200_k192_d6.json
  s0 = 71/200, k = 192, max_depth = 6
  cells 7077888 = fast-P0 6885504 + P0 0 + P1 179416 + subdivided 12968; boxes 6893536, deepest level 6
  J2 = int phi ds             >= 0.277748830418343
  J2 / pi_upper               >= 0.088410198598143
  claim (lower bound on C_2)   = 0.088410198598000
```

Negative controls (`controls/tamper_quadratic.py`,
`logs/tamper_quadratic.log`): the unaltered file is accepted; 28 of the 31
alterations of the December 18 list are applied and rejected (the other
three alter only the key `claim`, which this verifier does not read); 11 new
ones are rejected (`claim_quadratic` raised by one unit of its last digit or
by `1e-6`, missing, malformed; `phi` lowered with the claim kept, which
keeps (D) and lowers the integral). Two altered files that must be accepted
(`phi` and the claim lowered together) are accepted. Also run:
`--paranoid`, PASS (`logs/verify_c2_lower_paranoid.log`).

**Upper certificate.** Theorem U with `p = 2`, same verifier, same search
with `power=2`, starting from the line witness `p2_n01600.json`:
`n = 1600` annealed, then `12800` and `204800` by replication and descent
(Section 2.3; rows 5 and 6 of the table there).

**Result (conditional on the radius-profile limit).**

```text
0.088410198598 <= C_2 <= 0.088425558243
```

against the ledger endpoints `0.088183442492 <= C_2 < 0.088581212993`. The
new lower endpoint is `2.268e-4` above `(434 + 4 sqrt 2)/(1587 pi)` and
the new upper endpoint `1.557e-4` below the ledger one. The width
`1.536e-5` is larger than for `C_*`. The float values do not say
which side holds most of it: annealed words of 800 and 1600 labels give
`(B_1600 - B_800)/800 = 0.277783`, that is `0.088421` for `C_2` if the
finite-size law of Section 2.4 holds for this profile (observation).

## 6. Not done, and why

- **Relaxation that charges the floating marks** (Section 8 of the December
  18 note, "Next step"). Not started. For `C_*` its largest possible gain is
  now the width of the bracket, `3.40e-6`. Part of what it was meant to
  capture is captured by the lower cutoff: at `s_0 = 0.38` the marks between
  `0.1444` and `0.16` are charged. A model that is exact below
  `sqrt(2) - 1` needs the last three kept marks as its state; inequality
  (D) then has four variables, and a grid of the present accuracy is out of
  reach of this LP. For `C_2` there is more to gain (Section 5).
- A finer grid on the lower side (`k = 256`) and longer words on the upper
  side would each move an endpoint of `C_*` by a few `1e-7`.
- `--all-pairs` on the two certificates with `n = 204800`.
- Microscopic structure and closed form: not addressed.

## 7. Layout and reproduction

```text
NOTE.md                                 this note
upper/cyc_search.cjs                    float search for cyclic words (Node.js), untrusted
upper/make_cyclic_certificate.py        packaging of a word with a 12-digit claim, untrusted
upper/verify_cyclic_certificate.py      independent exact verifier (standard library)
upper/cert/                             six certificates (Section 2.3)
lower/generate_m2_cuts.py               cutting-plane generator (numpy, scipy), untrusted
lower/m2_s0_19over50_k192_d6.json       C_* lower certificate, for the December 18 verifier
lower/verify_quadratic_claim.py         exact verifier of a C_2 lower certificate (standard library)
lower/c2_m2_s0_71over200_k192_d6.json       C_2 lower certificate
controls/tamper_cyclic.py               negative controls and fuzz for the cyclic verifier
controls/tamper_quadratic.py            negative controls for the quadratic verifier
logs/                                   outputs of the recorded runs
.gitignore                              keeps scratch/ and __pycache__/ out of git
```

Environment: Windows 11, 16 logical cores, Python 3.14.3, numpy 2.4.3,
scipy 1.17.1 (HiGHS), Node.js 22.16.0. Run from
`research/cstar_bracket_2026-12/`. `V18` stands for
`../fable_cstar_2026-12`, `LU` for
`../../paper_assets/line_upper/certificates`; `scratch/` is a local folder
ignored by git. Times are wall-clock, with other jobs running on the same
machine.

Verification (exact, standard library):

| Command | Time |
|---|---:|
| `python -I -S V18/cert/verify_m2_certificate.py lower/m2_s0_19over50_k192_d6.json` | 11 s |
| the same with `--paranoid` | 2 min 16 s |
| `python -I V18/controls/tamper_controls.py lower/m2_s0_19over50_k192_d6.json` | 1 min 43 s |
| `python -I -S upper/verify_cyclic_certificate.py upper/cert/FILE.json` | 0.2 s to 2 s |
| the same with `--all-pairs`, `n = 1600`, `3200`, `12800` | 1 s, 5 s, 80 to 100 s |
| `python -I controls/tamper_cyclic.py upper/cert/FILE.json` | 2 s to 25 s |
| `python -I -S lower/verify_quadratic_claim.py lower/c2_m2_s0_71over200_k192_d6.json` | 36 s |
| the same with `--paranoid` | 2 min 43 s |
| `python -I controls/tamper_quadratic.py lower/c2_m2_s0_71over200_k192_d6.json` | 7 min |

Generation (untrusted; any output accepted by its verifier proves its own
claim):

| Command | Time |
|---|---:|
| `python lower/generate_m2_cuts.py --s0 19/50 --k 192 --depth 6 --out lower/m2_s0_19over50_k192_d6.json` | 9 min |
| `python lower/generate_m2_cuts.py --profile 2 --s0 71/200 --k 192 --depth 6 --out lower/c2_m2_s0_71over200_k192_d6.json` | 11 min |
| `node upper/cyc_search.cjs LU/p1_n01600.json scratch/w1600.json seed=2 T0=1e-4 T1=1e-6 proposals=4e8 report=1e8` | 5 min |
| `node upper/cyc_search.cjs scratch/w1600.json scratch/w12800.json rep=8 seed=15 proposals=4e8 report=2e8` | 3 min |
| `node upper/cyc_search.cjs scratch/w12800.json scratch/w204800.json rep=16 seed=21 proposals=1e9 report=5e8` | 28 min |
| `node upper/cyc_search.cjs LU/p2_n01600.json scratch/q1600_s3.json power=2 seed=3 T0=1e-4 T1=1e-6 proposals=4e8 report=1e8` | 5 min |
| `node upper/cyc_search.cjs scratch/q1600_s3.json scratch/q12800.json power=2 rep=8 seed=15 proposals=4e8 report=2e8` | 4 min |
| `node upper/cyc_search.cjs scratch/q12800.json scratch/q204800.json power=2 rep=16 seed=21 proposals=1e9 report=5e8` | 28 min |
| `python upper/make_cyclic_certificate.py scratch/WORD.json upper/cert/FILE.json` | 2 s |
| `python V18/explore/seam_search.py scratch/seam3200.json 2 12000`, then the packaging command | 4 s |
| ladder of Section 2.4: `LU/p1_n00200.json seed=1 T0=3e-4`, `p1_n00400 seed=3 T0=3e-4`, `p1_n00800 seed=3 T0=1e-4`, each with `T1=1e-6 proposals=4e8 report=1e8` | 2 to 4 min each |

The search uses binary64 arithmetic and a seeded generator. On the machine
above the words of `1600` and `12800` labels (`p = 1`) were regenerated
identically by the commands listed. The recorded run for `204800` labels
(`p = 1`) had `proposals=3e9` and was stopped after its checkpoint at `1e9`;
the certificate holds that checkpoint. Plain descent has no schedule, so a
run with `proposals=1e9` follows the same path; this equality was checked at
`12800` labels, not at `204800`. The words for `p = 2` were generated once.

```text
sha256 (files as stored by git, line feed endings)
511fb1226d65433118f7a48ed3ccd33e1d180795f0c4795e77af460ef78f9445  lower/m2_s0_19over50_k192_d6.json
2a2223fccd54f91f8bcbbefbe80a84758d571a9695808e3c853ee6a0e37bd2ed  lower/c2_m2_s0_71over200_k192_d6.json
76ec9eed7c74ff6315ba137c600db2d4c23a16ed7eae5ae8f66338e58e0cc93b  upper/cert/cyclic_n01600.json
244cadc95baa7b3ef9494ab91c819cfe658934428ff1899d1db6da3715a57f2b  upper/cert/cyclic_n03200_seam_repair.json
40c177102b48de195565f2b6acdb7c6eb56c5f17e31efaf22d50531fa119dd9a  upper/cert/cyclic_n12800.json
5a06fd2a96f2bc3c43157273a02449938902a65238bbe96c2c4d213e230f92d9  upper/cert/cyclic_n204800.json
4af726ac276e317c4298699641199c7ea6955bf3b5dc7f573272cd176d204797  upper/cert/c2_cyclic_n12800.json
72af7e8b482652231cad2154e6981f2c97ed4a12834870a52fedadcb116d1508  upper/cert/c2_cyclic_n204800.json
1223d3b1ee55ba4f8f09f987dd4f76a893117968a4e938b70b59c765867c127e  upper/verify_cyclic_certificate.py
48fdbc058d2c3cdd9e109e4da2959b72f5ea30b702ca1467236c84006c0ff2fd  lower/verify_quadratic_claim.py
```

`python -m pytest` on the worktree, with this folder as the only change:
149 passed, 6 skipped. Not run: `verify.py` (no tracked file changed);
hosted CI; any external review.

## 8. Points for an independent review

1. Theorem U: the three cases of the unrolled placement, the relabelling
   `(ceil(j/q)/n)^p >= (j/N)^p`, the use of monotonicity and, for `C_*`, of
   the existence of `E`.
2. `verify_cyclic_certificate.py`: that the integers proved in V3 and V4 are
   the ones built; the two forms of V4; Lemma W (the default mode skips arcs
   of length at least 1); the direction of the bound on pi in V5.
3. The two certificates with `n = 204800` were checked in the default mode
   only. Equality of the two modes rests on Lemma W, on four smaller
   certificates and on the fuzz test.
4. The lower endpoints inherit everything listed in Section 8 of the
   December 18 note: Lemma 4, Theorem 5, Lemma 6 and that verifier have not
   been independently reviewed. New here: cutoffs below `2/5` (Theorem 5 does
   not restrict the cutoff), depth 6, and `phi` lowered by a fixed margin
   instead of the smallest exact shift.
5. Theorem Q, and `verify_quadratic_claim.py`: that checks V1 to V3 of the
   December 18 verifier do not depend on `claim`, so that calling it with a
   substituted claim and `THRESHOLD = 0` still proves (D); the trapezoid
   formula for `J_2`.
6. Everything about `C_2` is conditional on the radius-profile limit of
   Paper II (existence of `E_2` and `C_2 = E_2/pi`). Both endpoints of `C_*`
   rest on the limit theorem of the limit note; the `liminf` forms do not.
7. Sections 2.4 and 4 and the float tables are observations. No certified
   statement uses the finite-size law or a float value.
8. Each certificate of `204800` labels is a file of 1.3 MB, slightly larger
   than the largest file tracked so far.

**Status on 2026-12-20.** The eight points above are as written on
2026-12-19.

- Merged. `main` was fast-forwarded from `4e02eb5` to `190436f`, the commit
  of this folder, on 2026-12-20.
- Adversarial review of 2026-12-20. By the author's report, a separate
  read-only session on commit `190436f` reviewed Theorem U, Lemma W and
  Theorem Q of this note and Lemma 4, Theorem 5 and Lemma 6 of the
  December 18 note. It found no gap and no counterexample. With code of its
  own it re-proved inequality (D) for the three stored pairs `(phi, h)` and
  premise (C) for the six placements. Its report and its code are not
  tracked in this repository.
- Point 3 stands. `--all-pairs` has not been run on the two certificates
  with `n = 204800`. By the same report the review re-proved (C) for them
  on the arcs shorter than 1, as the default mode does, so that case still
  rests on Lemma W.
- Not covered by that review: the limit theorem of the limit note
  (existence of `E`, `C_* = E/pi`), on which both endpoints of `C_*`
  depend; the radius-profile limit of Paper II, on which the reading of
  both endpoints of `C_2` depends (point 6); the generators and the word
  search (`lower/generate_m2_cuts.py`, `upper/cyc_search.cjs`,
  `upper/make_cyclic_certificate.py`), untrusted here; the negative
  controls of `controls/`.
- The report names no independent check of the step from (D) and (C) to
  the decimal endpoints: the exact integral `J`, the trapezoid sum `J_2`,
  the circumference and the bounds on pi (among the items of points 2
  and 5). That step rests on the verifiers.
- It is not the review of `RINGMIN_REVIEW_PROTOCOL.md`. No review under that
  protocol is recorded for this note in this repository; its registry was
  not read. The points above remain the list for it.
- The verifiers print the two endpoints of Section 5 as bounds on `C_2`.
  The condition on Paper II is stated in this note and in the ledger, not
  in their output.
