# The structure behind the bracket of C_*: separators, a closed-form model, and its distance from the optimum

```text
run_on=2026-12-21
base=main @ 277de06
branch=research/cstar-structure-2026-12 (not on main)
mode=STRICT (mathematical claims)
state=author-internal; exploratory; one adversarial read by a separate agent session (Section 8); no review under RINGMIN_REVIEW_PROTOCOL.md
scope=new files under research/cstar_structure_2026-12/ only
```

No manuscript, submitted package, tag, ledger, status file, roadmap,
certificate or verifier was changed. The certified enclosure
`0.140859570128 <= C_* <= 0.140862974434` of
`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md` is **unchanged** by this note:
nothing here is a certified endpoint. As in the two December notes, the
dossier of `AGENTS.md` Section 6 is folded into this note.

Below, the *December 18 note* is `research/fable_cstar_2026-12/NOTE.md`, the
*bracket note* is `research/cstar_bracket_2026-12/NOTE.md`, and the *limit
note* is `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md`.

## 0. Result

The question was what the optimum behind the bracket looks like, and whether
its structure gives an explicit expression for `C_*`.

**Structure.** A mark `>= 1/4` separates the word: no constraint acts across
it (Lemma S). In both certified cyclic words the marks `>= 1/4` form a
*backbone* of consecutive touching marks; every mark below `1/4` sits in the
gap between two consecutive backbone marks and lengthens it, on average, by
less than `1e-6`. Marks from about `1/7` to `1/4` fill their gap; marks
below about `1/7` have room to spare.

**Model 1.** The simplest continuous model with this structure has the value

```text
E_1 = 1/4 + sqrt(3) pi/36 + (sqrt(3)/6) asin(1/7) = 0.442530825767113712763675747263
C_1 = E_1/pi                                      = 0.140861936782748866102742998736
```

`C_1` lies inside the bracket, `2.367e-6` above the lower endpoint and
`1.038e-6` below the upper one. The test that could have excluded the model
did not exclude it.

**But `C_1` is probably not `C_*`.** Explicit words give `E <= E_1`
(Proposition S, proved here, not reviewed). A duality for gaps (Proposition
G, proved here, not reviewed) and a float linear program indicate that the
optimum is slightly lower: the best dual value found is `E_1 - 1.5e-7`,
with sampled violations that leave `E >= E_1 - 2.2e-7`. In units of `C`:

```text
0.14086186  <~  C_*  <=  C_1 = 0.1408619368        best estimate  C_* ~ 0.14086189
(float, sampled)        (Proposition S)            (extrapolated float LP)
```

So the outcome is a closed form that is an upper bound, about `4.5e-8`
above the estimated value (at most `7.1e-8` if the sampled lower estimate
holds), and numerical evidence against the equality: the float optimum has
a transition window (backbone marks from about 0.50 to 0.76, hosted marks
from 0.1438 to 0.19) that Model 1 does not describe, and no closed form is
proposed for it.

| Claim | Class |
|---|---|
| Lemma S (separators), its corollary, the gap-span formulas and the capacity (Section 2) | exact theorems, author-internal, unreviewed |
| The backbone structure of the two certified cyclic words (Section 3) | numerical observation (binary64 analysis of certified words); empirical pattern |
| Where inequality (D) of the stored lower certificate is tight (Section 4) | numerical observation (binary64 reading of certified data) |
| Model 1 and the closed forms `E_1`, `C_1` of its cost | definition; the 30 digits are a numerical evaluation (40-digit arithmetic, cross-checked by quadrature) |
| `C_1` lies in the certified enclosure | numerical observation with margin `1e-6` against an evaluation error below `1e-30` |
| Proposition S: `b_{28m} <= 28m E_1 + 2` | exact theorem with a hand proof, author-internal, **unreviewed** |
| `E <= E_1`, `C_* <= C_1` | proved corollary of Proposition S and of the limit theorem of the limit note; unreviewed; **not** a ledger endpoint |
| Proposition G (gap duality: a lower bound from two potentials) | exact theorem with a hand proof, author-internal, unreviewed |
| Float dual values `D`, sampled violations, `E >~ E_1 - 2.2e-7` | numerical observations: the potentials are floats and condition (G) is sampled, not enclosed |
| `C_* < C_1` strictly | numerical observation plus a heuristic argument (Section 6.3); no word below `n E_1` was built |
| `0.14086186 <~ C_*`, and `C_* ~ 0.14086189` | conjecture |
| The pairing rule of Model 1 holds for backbone marks above about 0.76 | conjecture, supported by the words and by the float LP |
| The variants "marks below `a_0` float" with `a_0` = 0.16, 0.17, 0.20, 0.25 as models of the optimum | disproved: their value is below the certified lower endpoint |
| `phi(1) = 2E`, i.e. the finite-size law reads `B_n ~ (n+1) E` | heuristic (scaling argument); the identity `a_1(1) = E_1` of Model 1 is checked to 40 digits |

## 1. Setting and notation

As in the limit note: the marks are `a_i = i/n`, a mark `a` has the *sign*
`s = sqrt(a)`, two points need the distance `|x_i - x_j| >= s_i s_j`,
`b_n` is the smallest span of the `n` marks on a line, `E = lim b_n/n`, and
`C_* = E/pi`. For a fixed order (a *word*) the smallest span is given by
the left-justified recursion `x_k = max_{j<k} (x_j + s_j s_k)`.

Everything below is stated for marks; signs are used inside formulas.
Capital letters `X, Y` or `h, l, f` are marks, `x, y, t` are signs when both
appear.

## 2. Separators (exact)

**Lemma S (separators).** Let a word contain three points `i < p < k` and
let the sign of `p` be at least `1/2` (mark at least `1/4`). In every
placement that satisfies the constraints `(i,p)` and `(p,k)`, the constraint
`(i,k)` holds.

*Proof.* `x_k - x_i = (x_k - x_p) + (x_p - x_i) >= s_p (s_i + s_k)
>= (s_i + s_k)/2 >= sqrt(s_i s_k) >= s_i s_k`, the last step because
`s_i s_k <= 1`. ∎

Call the points with mark `>= 1/4` the *backbone*, the others *hosted*. A
*gap* is the subword `(x; f_1, ..., f_m; y)` from one backbone point to the
next, with the hosted points between them.

**Corollary.** For a word that begins and ends with a backbone point, the
span is the sum of the spans of its gaps, each computed as a word on its
own. (In the recursion, a predecessor `j` before the last backbone point
`p` gives `x_j + s_j s_k <= x_p + s_p s_k`, by the lemma; so the positions
inside a gap, measured from its first point, follow the recursion of the
gap alone.)

**Gap spans.** Directly from the recursion, in signs:

```text
no hosted point            span = x y
one hosted point f         span = max( x y, f (x + y) )
two hosted points f, g     span = max( x y, f (x + y), g (x + y), x f + f g + g y )
```

**Capacity.** One hosted mark `f` costs nothing in the gap of two backbone
marks `X, Y` exactly when `sqrt(f) (sqrt X + sqrt Y) <= sqrt(X Y)`, that is

```text
f <= c(X, Y) = X Y / (sqrt X + sqrt Y)^2 .
```

`c` is increasing in both arguments, homogeneous of degree 1, and
`c(X, Y) >= min(X, Y)/4` with equality for `X = Y`. A mark exactly equal to
the capacity touches both backbone marks: this is the Ford-circle relation
`1/sqrt f = 1/sqrt X + 1/sqrt Y`.

`scripts/lemma_checks.py` tests the lemma, the corollary and the two span
formulas on random rational words with exact arithmetic (seed 20261221,
`logs/lemma_checks_seed20261221.log`: 8525 gaps in 400 words and 4000 gaps,
all equal). The tests are a guard against a slip in the proofs; the proofs
are the two paragraphs above.

## 3. Primal: the two certified cyclic words (numerical observation)

`scripts/primal_structure.py` rebuilds in binary64 the periodic placement of
`cyclic_n12800.json` and `cyclic_n204800.json` and reads it against Lemma S.
Log: `logs/primal_structure.log`. The exact circumference is the business
of the bracket note; here the float values are `5664.852559268` and
`90630.980739274`, that is `L/(pi n) = 0.140873326046` and `0.140862974433`.

### 3.1 Who is in the chain

A mark is called *critical* when the earliest and the latest position it
can take coincide (float slack below `max(1e-9, 20 x period spread)`; the
period spread, `9.5e-11` and `6.0e-9`, measures the rounding noise).

```text
mark interval    critical, n = 12800    critical, n = 204800
(0.00, 0.14]          0.0000                 0.0000
(0.14, 0.15]          0.0156                 0.0869
(0.15, 0.16]          0.2578                 0.2114
(0.16, 0.17]          0.4922                 0.3027
(0.17, 0.18]          0.7266                 0.4492
(0.18, 0.20]          0.8867                 0.6101
(0.20, 0.22]          0.9727                 0.8240
(0.22, 0.24]          0.9961                 0.9622
(0.24, 0.25]          1.0000                 0.9976
(0.25, 1.00]          1.0000                 1.0000
```

Every mark above `1/4` is critical. No mark below `0.14` is: the median
slack is `0.29` for marks below `0.05` and about `0.01` (`0.0089` and
`0.0103`) for marks in `(0.13, 0.14]`. Between `0.15` and `1/4` the
non-critical marks have median slacks from `2e-7` to `1.5e-5`: they are in
place up to the noise of the search, and the next table shows that they
fill their gap.

### 3.2 The backbone and its gaps

```text
                                               n = 12800      n = 204800
backbone marks (>= 1/4) = gaps                   9601           153601
gaps whose two backbone marks touch (1e-9)       8552 (0.891)   141017 (0.918)
mean excess of a gap over the product            3.35e-7        7.32e-8
hosted marks per gap: 0 / 1 / 2 / 3 / 4          6682/2655/248/16/0     107895/40585/4763/344/14
hosted marks above 1/9 per gap: 0 / 1 / 2        7824/1777/0            125157/28444/0
```

Consecutive backbone marks touch: the excess that remains is `1e-7` per gap.
No gap hosts two marks above `1/9`.

Largest hosted mark `f` of a gap, `n = 204800`, selected rows (all rows, and
the table for `n = 12800`, are in the log):

```text
f interval       gaps   flank hi   flank lo    4f     f/capacity   sd
[0.090,0.100)    1794   0.7555     0.4336    0.3803    0.7023    0.0584
[0.110,0.120)    2047   0.7883     0.4085    0.4600    0.8555    0.0608
[0.130,0.140)    2048   0.7331     0.4500    0.5400    0.9625    0.0234
[0.140,0.145)    1024   0.6400     0.5219    0.5700    0.9926    0.0071
[0.145,0.150)    1024   0.6254     0.5582    0.5900    1.0000    0.0000
[0.150,0.160)    2048   0.6459     0.5963    0.6200    1.0000    0.0000
[0.160,0.170)    2048   0.6768     0.6445    0.6600    1.0000    0.0001
[0.170,0.180)    2048   0.7089     0.6916    0.7000    1.0000    0.0000
[0.180,0.200)    4096   0.7627     0.7573    0.7600    1.0000    0.0000
[0.200,0.220)    4096   0.8427     0.8373    0.8400    1.0000    0.0000
[0.220,0.250)    6144   0.9418     0.9381    0.9400    1.0000    0.0000
```

- A hosted mark above about `0.145` **equals the capacity of its gap** (ratio
  1.0000, standard deviation 0.0000): it touches both flanks, and the
  flanks touch each other up to a small excess. For the last three rows the
  mean excess of the gap over the product of the flanks is `2.7e-7`,
  `4.5e-7` and `1.3e-6`, and `45%`, `25%` and `7%` of the gaps touch to
  `1e-9` (column "gap touching" of the log). Labels are integers, so a
  hosted label cannot sit between two equal flanks; it sits slightly above
  the capacity.
- For `f >= 0.18` the two flanks are **equal** up to the spacing of the
  word, and equal to `4f` (mean `|hi - lo| = 0.005`, mean of
  `(hi + lo)/2 - 4f` at most `2e-5`). Below `0.18` the flanks are
  increasingly unequal: mean `|hi - lo|` = 0.017 for `f` in `[0.17, 0.18)`,
  0.032 in `[0.16, 0.17)`, 0.050 in `[0.15, 0.16)`.
- A hosted mark below `0.14` does not fill its gap. On average it sits
  between a high and a low backbone mark.

Backbone pairs that host no mark `>= 0.16`, by the larger mark `h`
(`n = 204800`):

```text
h interval      pairs   mean l    sd       1 - 3h/4 at the mean h
[0.55,0.60)      9090   0.5632   0.0070   0.5592
[0.60,0.65)     18304   0.5374   0.0227   0.5311
[0.65,0.70)     16405   0.4963   0.0226   0.4936
[0.70,0.75)     14381   0.4560   0.0131   0.4560
[0.75,0.80)     15431   0.4191   0.0110   0.4193
[0.80,0.85)     15454   0.3815   0.0111   0.3815
[0.85,0.90)     15409   0.3438   0.0110   0.3437
[0.90,0.95)     15339   0.3062   0.0109   0.3062
[0.95,1.00)     15355   0.2688   0.0109   0.2688
```

Above `h = 0.70` the smaller mark is `l = 1 - 3h/4` within `0.0002` (the
standard deviation `0.011` is the width of the bin: `0.05 x 3/4 / sqrt 12`).
Below `0.70` it is not.

The order of the gaps along the word is free. Backbone marks `>= 0.72` have
0, 1 or 2 adjacent hosting gaps with frequencies `0.547`, `0.407`, `0.046`;
gaps hosting a mark `>= 0.16` are one in `8.33` of all gaps, which is the
count `0.09 n` of such marks against `0.75 n` gaps.

### 3.3 The envelope state of Proposition 1

Proposition 1 of the December 18 note carries, after each point, the upper
envelope `G_i` of the lines `-d_j + s_j u`. In both words the envelope has
**exactly one live line after every backbone mark** (9601 of 9601, and 9588
of 9588 sampled) and 2 to 4 after a hosted mark (2: 2993, 3: 203, 4: 3 at
`n = 12800`). This is Lemma S in the language of the envelope: a backbone
mark resets the state to its own line. The "at most 4 live lines" of the
December 18 note are the hosted marks inside one gap.

### 3.4 What changes with n

Little, and the comparison is weak: by Section 2.3 of the bracket note the
word of 204800 labels is the word of 12800 replicated 16 times and improved
by descent, and that one is the annealed word of 1600 replicated 8 times.
The two words are not independent samples. Between them the fraction of
touching gaps rises from `0.891` to `0.918`, the mean excess per gap falls
from `3.4e-7` to `7.3e-8`, and the smallest critical mark moves from `0.1478`
to `0.1448`. In the tables of Section 3.2 the rows of the hosted marks above
`0.145` and the pairs table agree within `0.0005`; the rows of the free
marks below `0.14` differ in the second decimal (`f/capacity` `0.698`
against `0.702` in the first row), as expected of marks that are not
pinned. In the hosting gaps with `f >= 0.18` the mean excess falls from
`1.7e-6`-`3.9e-6` to `2.7e-7`-`1.3e-6`. The critical fractions of Section
3.1 differ, as the table shows, in part because the tolerance follows the
noise. The structure does not depend on `n`; what improves is the polish. The words
built from the model in Section 5.4 have the same statistics at every `n`
by construction.

## 4. Dual: the stored lower certificate (numerical observation)

`scripts/dual_structure.py` reads `phi` and `h` of
`lower/m2_s0_19over50_k192_d6.json` in binary64. Log:
`logs/dual_structure.log`. It recomputes `J = 0.442523390704`,
`J/pi = 0.140859570129` (certified claim `0.140859570128`).

Inequality (D) of Theorem 5 is
`max(s u, t u - s t) + h(s,u) - h(t,s) >= phi(u)` for consecutive kept
signs `t, s, u`.

1. **Where (D) is tight.** Of the `193^3` node triples, 562877 have slack
   below `1e-9` (smallest `6.4e-13`). In 562873 of them the maximum is
   attained by `s u` alone, with a margin of more than two grid steps; in
   none by the second-neighbour term `t u - s t`; 4 are near the kink. The
   certificate is tight only where consecutive kept marks touch.
2. **Who precedes whom.** The signs `s` that precede `u` in a tight triple
   are, for a backbone `u`, a narrow band around the pairing of Section 3:

   ```text
   u^2 = 0.8993   tight s^2 in 0.3218-0.3292    1 - 3u^2/4 = 0.3255
   u^2 = 0.6977   tight s^2 in 0.4761-0.4806    1 - 3u^2/4 = 0.4767
   u^2 = 0.4497   tight s^2 in 0.7305-0.7360    4(1 - u^2)/3 = 0.7337
   u^2 = 0.3002   tight s^2 in 0.9302-0.9365    4(1 - u^2)/3 = 0.9330
   ```

   For a hosted `u` (`u^2 < 1/4`) a whole band of predecessors up to 1 is
   tight (`u^2 = 0.2005`: `s^2` from `0.64` to `1`): the certificate does
   not single out the flank `4u^2`.
3. **`phi` against Model 1.** With the potentials of Section 5.5,
   `max |phi - phi_1| = 1.95e-4` over the nodes; `2.9e-5` on backbone marks
   in `[0.25, 0.50)`, `2.6e-5` on `[0.68, 1]`, and a systematic
   `-1.6e-4` for marks below `0.17`. `phi(1)/2 = 0.442520045` against
   `E_1 = 0.442530826`.
4. **Where the certificate loses.** Along the certified word of 204800
   labels (175227 kept marks) the slacks of (D) add up to `1.747755`, which
   is the float circumference minus the sum of `phi`: `9.97e-6` per kept
   mark. With `H` a mark `>= 4/7`, `L` a mark in `[1/4, 4/7)` and `f` a
   mark below `1/4`:

   ```text
   triple (t,s,u)   share of triples   mean slack   share of the total slack
   H f H               0.117            6.56e-5        0.772
   H L H               0.370            1.99e-6        0.074
   L H L               0.277            2.07e-6        0.057
   L f H, H f L        0.006            1.2e-4         0.072
   others              0.230            1.1e-6         0.025
   ```

   Three quarters of the distance between the certificate and the word is
   paid where a hosted mark stands between two high marks.

So the dual coincides with the primal on the backbone (same pairing, chain
branch only) and is loose exactly on the hosting gaps. A second-neighbour
potential `h(t,s)` cannot express "this gap is full": that is a statement
about a gap, which is the unit of Section 6.

## 5. Model 1

### 5.1 What counts as a refutation

Fixed before the 40-digit evaluation and before any word was built from the
model (they are the docstring of `scripts/model_value.py`). A hand
evaluation of the closed form to nine digits existed when they were written;
the criteria were not changed afterwards.

- **R1.** The model claims to describe an optimal structure. If
  `C_1 = E_1/pi` lies outside `[0.140859570128, 0.140862974434]` the model
  is excluded: below, it describes no placement; above, a placement that is
  not optimal.
- **R2.** The closed form must agree to `1e-25` with a direct quadrature of
  the cost density, and with the dual integral of the potentials of the
  model. A disagreement is an error of derivation.
- **R3.** Words built from the model must have a float span `n E_1 + O(1)`.
  An excess that grows with `n` excludes the model as a description of a
  feasible structure.

R1 can exclude the model; it cannot confirm that the model is optimal.
Section 6 is the test of optimality: on its float evidence the model misses
the optimum by about `1.5e-7`.

### 5.2 The model

Three classes of marks, uniform in the mark as the data are:

```text
high marks          h in [4/7, 1]
low backbone marks  l in [1/4, 4/7)
hosted marks        f in [1/7, 1/4)   in contact
                    f in (0, 1/7)     free
```

Pairing rule. Every backbone mark has two backbone neighbours.

- (A) A hosted mark `f >= 1/7` stands between two high marks equal to `4f`
  and fills their gap: `c(4f, 4f) = f`.
- (B) A low mark `l` stands between two high marks equal to `4(1 - l)/3`;
  that is, the low neighbours of a high mark `h` are `1 - 3h/4`.
- A high mark `h` gives one quarter of its two sides to (A) and three
  quarters to (B).
- Marks below `1/7` are placed in gaps of type (B) with room to spare and
  cost nothing.

Where the numbers come from. Let the lowest hosted mark in contact be
`a_0`, and let the high marks start at `4 a_0`. The backbone marks in
`[1/4, 4a_0)` need two sides each, `2(4a_0 - 1/4)`; the high marks offer
`2(1 - 4a_0)` sides, of which the hosted marks in `[a_0, 1/4)` take two
each, `2(1/4 - a_0)`. The balance `4a_0 - 1/4 = 1 - 4a_0 - 1/4 + a_0`
gives `a_0 = 1/7`. The rule (B) is the decreasing matching of the two
uniform densities with the weights `3/2` and `2`: `dl = -(3/4) dh`,
`l(1) = 1/4`, and then `l(4/7) = 4/7` closes the interval. A product of
signs is supermodular, so among matchings the decreasing one is the
cheapest.

### 5.3 Value

A unit of high marks near `h` has 2 sides: `1/2` of type (A) and `3/2` of
type (B). A gap (A) has two high sides and span `h`; a gap (B) has one and
span `sqrt(h (1 - 3h/4))`. The cost per unit of high mark is therefore
`h/4 + (3/2) sqrt(h (1 - 3h/4))`:

```text
E_1 = int_{4/7}^{1} [ h/4 + (3/2) sqrt( h (1 - 3h/4) ) ] dh
    = 33/392 + (3/2) int_{4/7}^{1} sqrt( h (1 - 3h/4) ) dh
    = 1/4 + sqrt(3) pi/36 + (sqrt(3)/6) asin(1/7)
    = 0.442530825767113712763675747263

C_1 = 1/(4 pi) + sqrt(3)/36 + sqrt(3) asin(1/7)/(6 pi)
    = 0.140861936782748866102742998736
```

`scripts/model_value.py`, `logs/model_value.log` (mpmath, 40 digits):

```text
R2  closed form minus quadrature of the cost density     5.7e-42
    closed form minus dual integral of (a_1, R_1)        5.7e-42      passed
R1  C_1 - lower endpoint = 2.36665e-6
    upper endpoint - C_1 = 1.03765e-6                                 passed
    position: 0.6952 of the width above the lower endpoint
```

The evaluation error is below `1e-30`; the bracket is `3.40e-6` wide.

### 5.4 Words: Proposition S

**Proposition S.** For every `m >= 1` there is an order of the marks
`1/n, ..., n/n`, `n = 28m`, with span at most `n E_1 + 2`. Hence
`b_{28m} <= 28m E_1 + 2`, and by the limit theorem `E <= E_1`,
`C_* <= C_1`.

*Construction.* Write a mark as its label `i` (mark `i/n`); the capacity is
homogeneous, so it can be computed on labels.

- High marks `H_j = 16m + j`, `j = 1, ..., 12m`, in increasing order. The
  place between `H_g` and `H_{g+1}` is the *slot* `g`, `g = 1, ..., 12m - 1`.
- The slots `g = 4k`, `k = 1, ..., 3m - 1`, receive the label `4m + k`.
- The other `9m` slots, numbered `r = 1, ..., 9m` in increasing order of
  `g`, receive the backbone label `b_r = 16m + 1 - r`.
- The labels `1, ..., 4m` go, one each, on the two sides of `b_r` for
  `r = 1, ..., 2m`: the label `2r - 1` before `b_r`, the label `2r` after
  it. (Any assignment works: the proof uses only that they are at most
  `4m`.)
- The label `7m` (mark `1/4`) is appended after `H_{12m}`.

All `28m` labels are used once: `12m + (3m - 1) + 9m + 4m + 1`.

*Proof.* The backbone labels are the `H_j`, the `b_r >= 7m + 1` and `7m`;
the word begins and ends with one, so by the corollary of Lemma S its span
is the sum of the spans of its gaps.

(a) The label `4m + k` is in the gap of `H_{4k} = 16m + 4k` and
`H_{4k+1}`, whose capacity is at least `min/4 = 4m + k`. It fits.

(b) The label on a side of `b_r`, `r <= 2m`, is at most `4m`, and the gap
is `(H_g, b_r)` or `(b_r, H_{g+1})` with `g = r + floor((r-1)/3)
>= (4(r - 1) + 1)/3`. With `u = (r - 1)/m` in `[0, 2)` the two backbone
labels are at least `m (16 + 4u/3)` and equal to `m (16 - u)`, so the
capacity is at least `m c(16 + 4u/3, 16 - u)`. Now `c(X, Y) >= 4` is
`X Y - 4 (X + Y) >= 8 sqrt(X Y)`; here the left side is
`128 + 4u - 4u^2/3 > 0`, and squaring,

```text
(128 + 4u - 4u^2/3)^2 - 64 (256 + 16u/3 - 4u^2/3) = 64 u p(u),
p(u) = 32/3 - 15u/4 - u^2/6 + u^3/36 .
```

`p' = -15/4 - u/3 + u^2/12 < 0` on `[0, 2]` and `p(2) = 49/18`, so
`p > 0`. The capacity is at least `4m`: the label fits.

(c) So every gap has the span of its two backbone signs, and in labels

```text
n x span = sum_{k=1}^{3m-1} sqrt(H_{4k} H_{4k+1})
         + sum_{r=1}^{9m} sqrt(b_r) ( sqrt(H_g) + sqrt(H_{g+1}) )
         + sqrt(28m x 7m) .
```

The last term is `n/2`, a span `1/2`. The first sum is at most
`sum (16m + 4k + 1) = (3m - 1)(22m + 1) < 66 m^2`, a span below
`66m^2/(28m) = n x 33/392`. In the second, `H_{g+1} <= 16m + (4r + 2)/3`,
so with `psi(rho) = 2 sqrt((4/7 + 4 rho/3)(4/7 - rho))` on `[0, 9/28]` the
term of `r` is, as a span, at most
`2 sqrt((4/7 + 4r/(3n) + 2/(3n)) (4/7 - r/n + 1/n))
<= psi(r/n) + 8/(3n)`: the geometric mean is concave, its two partial
derivatives are at most `1/2` and `1` on the range (first factor in
`[4/7, 1]`, second in `[1/4, 4/7]`). There are `9n/28` terms, which adds at
most `6/7`. `psi` increases up to `rho = 1/14` and then decreases, with
total variation below `0.17`, so `sum_r psi(r/n) <= n int psi + 0.17`.
Finally `int_0^{9/28} psi = (3/2) int_{4/7}^{1} sqrt(h (1 - 3h/4)) dh`
with `h = 4/7 + 4 rho/3`. Together: span `<= n E_1 + 1/2 + 6/7 + 0.17
< n E_1 + 2`.

(d) The limit note proves that `E = lim b_n/n` exists (and that
`E = inf (b_n + 1)/n`), so `E <= E_1`. ∎

Checks (`scripts/lemma_checks.py`, `scripts/model_words.py`, logs of the
same names):

- for `m = 1, ..., 60` all `12750` hosted labels of the word fit, in exact
  integer arithmetic; the polynomial identity of (b) in exact rationals at
  9 points (it has degree 4), `c >= 4` and `p > 0` on a grid, `p(2) = 49/18`;
- the float span of the word, by the recursion with all pairs, equals the
  sum of the backbone products to `2.4e-10`, and

  ```text
  n               700       2800      11200     44800     89600
  span - n E_1    0.113162  0.113576  0.113680  0.113706  0.113710
  ```

  bounded, as R3 requires (the proof allows 2).

Cyclic words with the same pair statistics (`cyclic_word` in
`model_words.py`: a zigzag ring of high marks, every fourth slot hosting,
free marks in the roomiest sides) have float circumference
`n E_1 + 0.4799` to `n E_1 + 0.4798` for `n = 1400 x 2^k` up to `44800`,
and at `n = 204800` (`n E_1 + 0.579`)

```text
built from Model 1       90630.892241     L/(pi n) = 0.140862836884
certified word           90630.980739     L/(pi n) = 0.140862974433
```

The word written down from the model, with no search, is `0.0885` shorter
than the annealed and polished word that carries the certified upper
endpoint. This is a float comparison: no certificate was made for the new
word (Section 9).

### 5.5 The potentials of Model 1

Write `K(x, y) = x y - a(x) - a(y) - R(x y/(x + y))` for backbone signs
`x, y`, a function `a` on `[1/2, 1]` and a function `R` on hosted signs.
Asking `K = 0` on the pairs of the model, and stationarity along them,
gives with `s_m = 2/sqrt 7`:

```text
a_1'(t) = sqrt(1 - 3 t^2/4)          for t in [s_m, 1]
a_1'(s) = sqrt(4 (1 - s^2)/3)        for s in [1/2, s_m]
a_1(s_m) = 2/7
R_1(f)  = 4 f^2 - 2 a_1(2f)          for f in [1/sqrt 7, 1/2),   R_1 = 0 below
phi_1   = 2 a_1 on the backbone,  R_1 on hosted signs
```

`R_1(1/sqrt 7) = 0` and `R_1'(1/sqrt 7) = 0`: the charge of a hosted mark
starts at `1/7` with zero slope. `a_1(1/2) = 0.0574691742`,
`R_1(1/2) = 0.1149383485`, and

```text
int_{1/4}^{1} 2 a_1(sqrt u) du + int_{1/7}^{1/4} R_1(sqrt u) du = E_1     (to 5.7e-42)
a_1(1) = E_1                                                               (to 40 digits)
```

*Remark (heuristic).* `phi(1) = 2E` is what scaling predicts: marks uniform
on `[0, T]` cost `T^2 E` per unit of the original count, and the charge of
the top mark is the derivative `2TE`. The finite-size law of the bracket
note, `B_n ~ nE + phi(1)/2`, then reads `B_n ~ (n + 1) E`.

## 6. Evidence that Model 1 is not the optimum

### 6.1 Proposition G (gap duality)

**Proposition G.** Let `a: [1/2, 1] -> R` and `R: (0, 1/2] -> [0, inf)` be
bounded and Riemann integrable, and assume that for all backbone signs
`x, y`, all `m >= 0` and all hosted signs `f_1, ..., f_m` (below `1/2`)

```text
(G)    span(x; f_1, ..., f_m; y)  >=  a(x) + a(y) + R(f_1) + ... + R(f_m) .
```

Then

```text
E  >=  D(a, R) = int_{1/4}^{1} 2 a(sqrt u) du + int_0^{1/4} R(sqrt u) du .
```

*Proof.* Take an optimal order of the marks `i/n` and add a point of sign 1
before it and one after it. The span grows by at most 2 (put them at
distance 1 from the two ends: every constraint with them asks at most 1).
The new word begins and ends with a backbone point, so its span is the sum
of the spans of its gaps (Section 2). Every hosted mark is in one gap and
every backbone mark of the original word is an end of two. By (G),
`b_n + 2 >= sum_{i >= n/4} 2 a(sqrt(i/n)) + sum_{i < n/4} R(sqrt(i/n))
+ 2 a(1)`. Divide by `n`: `u -> a(sqrt u)` and `u -> R(sqrt u)` are bounded
and Riemann integrable (their sets of discontinuity are the images of those
of `a` and `R` under the squaring map, which is Lipschitz, so they are
null), the two sums are Riemann sums of them, and `(2 a(1) - 2)/n -> 0`. ∎

**Reduction of (G) to at most two hosted points.** Deleting a point does
not increase a span, so hosted points with `R = 0` can be dropped. Let

```text
D_end = sup [ a(x) + R(f)/2 - x f ],      S_int = inf [ f g - (R(f) + R(g))/2 ]
```

over backbone `x` and hosted `f, g` with `R > 0`. Consecutive points give
`span >= x f_1 + sum f_i f_{i+1} + f_m y`, hence
`span - a(x) - a(y) - sum R(f_i) >= (m - 1) S_int - 2 D_end`. If
`S_int >= D_end` and `S_int >= 0`, (G) holds for every `m >= 3`.

For `m <= 1` and `R` nondecreasing, (G) is `K(x, y) >= 0` with the `K` of
Section 5.5 (a hosted sign up to the capacity) together with
`f (x + y) >= a(x) + a(y) + R(f)` above the capacity. The value `R(1/2)`
enters only through `K(1, 1)`; hosted signs are below `1/2`.

Proposition G is to gaps what Theorem 5 of the December 18 note is to
second neighbours. By Section 4 the hosting gaps are where Theorem 5 loses.

### 6.2 The float linear program

`scripts/gap_dual_lp.py` maximises `D(a, R)` over piecewise-linear `a` and
nondecreasing `R >= 0` on `N` cells each, under `K >= 0` at the pairs of
nodes, and then samples (G): `K` on grids 4 and 16 times finer than the LP
(`K4`, `K16`); one hosted sign above the capacity on `401^3` points (`V1`);
two hosted signs on `81^2 x 121^2` points (`V2`); and the two numbers for
`m >= 3`. The grids of `V1` and `V2` are fixed, hence coarser than the LP
for `N >= 800`. With `v <= 0` the worst sampled violation, `a + v/2`
satisfies the sampled conditions and `D + 3v/4` is the corresponding value.
Log: `logs/gap_dual_lp.log` (HiGHS interior point; three runs gave the same
digits).

```text
N      D - E_1      K4          K16         V1         V2   D_end   S_int    D + 3v/4 - E_1   (D + 3v/4)/pi
200    -6.362e-7   -1.142e-6   -1.240e-6   -1.142e-6   0    0.0620  0.1327    -1.566e-6      0.140861438298
400    -2.658e-7   -4.660e-7   -5.071e-7   -5.5e-9     0    0.0627  0.1324    -6.461e-7      0.140861731127
800    -1.733e-7   -1.190e-7   -1.295e-7   -5.0e-9     0    0.0630  0.1323    -2.704e-7      0.140861850700
1600   -1.502e-7   -9.554e-8   -9.554e-8   -8.6e-8     0    0.0631  0.1322    -2.218e-7      0.140861866178
```

Up to `N = 800` the worst `K` sits between two nodes near the top and grows
by `9%` on the finer grid; at `N = 1600` it sits at the signs
`(0.7291, 0.8084)`, inside the window, and the two grids agree.

The successive differences of `D` are `3.70e-7`, `9.25e-8`, `2.32e-8`:
ratios `4.01` and `3.99`. The geometric extrapolation is
`D = E_1 - 1.424e-7`, that is `0.140861891452` in units of `C`.

What the solution looks like at `N = 1600`:

- `|a - a_1|` is at most `1.01e-6` on backbone marks in `[0.25, 0.50]` and
  in `[0.68, 1]`; `|R - R_1|` at most `2.01e-6` on hosted marks in
  `[0.17, 0.25]`.
- In the middle the difference does not shrink with `N`: `3.1e-5` for `a`
  on marks in `[0.50, 0.68]`, `6.2e-5` for `R` on marks in `[0.13, 0.17]`.
- `R` becomes positive at the mark `0.14376`, not at `1/7 = 0.14286`.
- Tight pairs: the equal pairs for marks from `0.5738` to 1; the curve
  `l = 1 - 3h/4` (within `0.0052`); and 3399 pairs of unequal marks with
  capacity above `0.144`, larger mark in `[0.595, 0.755]`, smaller in
  `[0.505, 0.753]`, capacity up to `0.1885`. These are hosting gaps with
  unequal flanks. Model 1 has none; the certified words have them for
  hosted marks below `0.18` (Section 3.2).

### 6.3 Why

`scripts/model_stability.py`, `logs/model_stability.log`.

1. **Room above 1/7.** The pairs `(h, 1 - 3h/4)` of the model have capacity
   above `1/7` for every `h` in `(4/7, 0.6985)`, up to `0.143841` at
   `h = 0.6347`. Marks slightly above `1/7` fit there for free, yet the
   model puts them in contact between two marks `4f` and charges them
   `R_1 > 0`. On those pairs `K_1 = -R_1 < 0`.
2. **Equal flanks are unstable at the bottom.** Along the equal pairs
   `K_1(t, t) = 0`, and across them
   `K_1(t - d, t + d) = c_2(t) d^2 + O(d^4)` with
   `c_2(t) = 1 - s_B'(t) - 2 s_B(t)/t`, `s_B(t) = sqrt(1 - 3t^2/4)`.
   `c_2 < 0` exactly for marks `4/7 < h = t^2 < 8/(10 + sqrt 7) = 0.632624`
   (`c_2 -> -1/4` as `h` decreases to `4/7`). The expansion needs
   `t - d >= s_m`: `a_1''` jumps at `s_m`, so it says nothing at `h = 4/7`
   itself. The log confirms the coefficient by finite differences. For
   hosted marks between `1/7` and `0.158`, flanks that are slightly unequal
   are cheaper than the model allows.
3. **Size.** On a grid of `2001` signs, `K_1` is negative on `3.8%` of the
   pairs, down to `-9.15e-5` at the marks `(0.5476, 0.6646)`, capacity
   `0.1505`. So `(a_1, R_1)` does not satisfy (G). They are the
   potentials fixed by tightness on the pairs of the model (Section 5.5); a
   pairing whose potentials are not feasible is not optimal for the
   transport problem of which (G) is the dual. This last step is a
   continuum argument, not a proof.

The effect on the value is far smaller than `9e-5` because it is confined
to a window and the potentials adjust: `1.5e-7`.

A direct variant confirms the sign but not the size. Let the marks in
`[1/7, a_0)` float and pair the backbone marks between `1 - 3a_0` and
`4a_0` as `h <-> 1 + a_0 - h`; the cost `F(a_0)` behaves as
`E_1 - 3.6 (a_0 - 1/7)^3` near `1/7` (read from the table):

```text
a_0             0.1433      0.14378     0.15        0.16        0.25
F(a_0) - E_1   -3.1e-10    -2.8e-9     -1.28e-6    -1.74e-5    -3.66e-3
```

The capacity count of item 1 allows `a_0` up to somewhat below `0.14378`
(there is `0.094` of `h` with capacity `>= 0.1433` for `0.00044` of marks),
which is worth at most `2.8e-9`: fifty times less than the LP finds. The
optimum needs the unequal hosting pairs, not only a shift of `a_0`. No
words were built for this variant; its gain at reachable `n` is far below
the `O(1)` term.

`F(a_0)` is a cost only while the floating marks fit. At `a_0` = 0.16,
0.17, 0.20 and 0.25, `F(a_0)` is `E_1 - 1.737e-5` or lower, below the
certified lower endpoint times pi, `0.442523390702 = E_1 - 7.4e-6`: those
variants, including the plain chain on `[1/4, 1]` with everything below
floating (`a_0 = 1/4`), are **excluded by the certified lower endpoint**
(criterion R1).

## 7. Outcome

**Conjecture 1 (structure).** For large `n` an optimal word has, up to
`o(n)` marks: all marks `>= 1/4` in a touching backbone; one hosted mark
per hosting gap, equal to the capacity of the gap, for the marks between a
threshold `a_0` and `1/4`; the marks below `a_0` free. Backbone marks above
about `0.76` follow Model 1: a hosted mark `f` between two marks `4f`, and
low neighbours `1 - 3h/4`. `a_0` is about `0.1438`, slightly above `1/7`.

**Conjecture 2 (value).**

```text
C_1 - 7.1e-8  <  C_*  <  C_1 ,      C_1 = 1/(4 pi) + sqrt(3)/36 + sqrt(3) asin(1/7)/(6 pi)
0.14086186    <  C_*  <  0.1408619368
```

The upper side with `<=` is Proposition S. The lower side is the float
value `D + 3v/4` at `N = 1600`. The best estimate is the extrapolated
`C_* ~ 0.14086189`.

**Negative result.** No closed form is proposed for `C_*` itself. Model 1
passes the bracket and, on the float evidence of Section 6, misses the
optimum by about `4.5e-8` in `C`; the variants with `a_0` from `0.16` up
are excluded by the certified lower endpoint. The optimum in the window
(backbone marks `0.50` to `0.76`, hosted marks `0.1438` to `0.19`) is the
solution of a transport problem with a free boundary, seen here only
through a float LP.

If Propositions S and G survive review and a certificate is made for (G),
the bracket would be about `[0.14086186, 0.14086194]`, `8e-8` wide against
`3.4e-6` today. That is a forecast, not a result.

## 8. Limits

- Lemma S, Proposition S and Proposition G were written by one session. A
  separate agent session read them adversarially on 2026-12-21, read-only,
  with code of its own: it rebuilt the word of Proposition S from the text
  (`m` = 1, 2, 3, 5, 10 at 60 digits, `m` up to 400 in binary64, all-pairs
  recursion), checked every inequality of step (c) term by term for `m` up
  to 300, the polynomial identity in exact rationals, the closed form of
  `E_1` to 60 digits and by an antiderivative, Lemma S and the gap spans on
  9167 exact gaps, and the coefficient `c_2`. It found no error. Its two
  gaps in the proof of Proposition G (the limit, the value `R(1/2)`) and
  its remarks on wording and rounding are applied in this text. That read
  is not a review under `RINGMIN_REVIEW_PROTOCOL.md`, its scripts are not
  in the folder, and it did not check Section 10. The checks of
  `lemma_checks.py` are tests, not proofs.
- Sections 3 and 4 are binary64 readings of certified objects. The two
  certified words are not independent (Section 3.4).
- The dual values are floats and (G) is sampled: `K` on grids 4 and 16
  times finer than the LP, `V1` and `V2` on fixed grids that are coarser
  than the LP at `N >= 800`. A violation between sample points would lower
  `D + 3v/4`. Nothing here is an enclosure.
- `C_* < C_1` has no primal witness: no word with span below `n E_1` was
  built.
- That the gap transport problem has no duality gap, so that the LP value
  is `E` and not only a lower bound, is assumed in the estimate
  `C_* ~ 0.14086189`.
- Everything that mentions `C_*` uses the limit theorem of the limit note,
  like the ledger endpoints.
- Not kept: an integer pair LP with hosting quotas at `n <= 800` and a
  continuum primal LP on cell midpoints. Both overshoot by `O(1/N)` for the
  same reason (a mark that cannot equal the capacity on the grid wastes a
  gap), and were replaced by the dual LP, which evaluates `R` at the
  capacity. Their scripts are not in the folder and no claim rests on them.

## 9. Not done, and why

- **No new certificate.** The word of 204800 labels built from Model 1
  would give, with the existing cyclic verifier, an upper endpoint near
  `0.1408628369` (`1.4e-7` below the present one). A cyclic word pays
  `O(1/n)`: to approach `C_1` through certificates takes `n` of order
  `1e7`. Proposition S gives `C_1` at once but needs a referee, not a
  computation. Neither was done: the task forbids new certificates without
  asking.
- **No ledger entry, no change to `CURRENT_STATUS.md` or the roadmap.**

## 10. Layout and reproduction

```text
NOTE.md                         this note
scripts/common.py               shared float helpers, the closed forms of Model 1
scripts/primal_structure.py     Section 3
scripts/dual_structure.py       Section 4
scripts/model_value.py          Sections 5.1, 5.3, 6.3 (criteria R1, R2; the family F)
scripts/model_words.py          Section 5.4 (criterion R3; the word of Proposition S)
scripts/lemma_checks.py         Sections 2 and 5.4 (seeded exact tests)
scripts/gap_dual_lp.py          Section 6.2
scripts/model_stability.py      Section 6.3
logs/                           outputs of the recorded runs
```

The scripts read `research/cstar_bracket_2026-12/upper/cert/` and
`research/cstar_bracket_2026-12/lower/`; they write nothing.

Environment: Windows 11, Python 3.14.3, numpy 2.4.3, scipy 1.17.1 (HiGHS),
mpmath 1.3.0. Run from `research/cstar_structure_2026-12/`; each line was
run as shown, with the output redirected to the log named on the right
(carriage returns removed).

```text
python -B scripts/primal_structure.py cyclic_n12800.json cyclic_n204800.json    2 s    logs/primal_structure.log
python -B scripts/dual_structure.py                                             1 s    logs/dual_structure.log
python -B scripts/model_value.py                                                1 s    logs/model_value.log
python -B scripts/model_words.py                                                1 s    logs/model_words.log
python -B scripts/lemma_checks.py            (seed 20261221, the default)       1 s    logs/lemma_checks_seed20261221.log
python -B scripts/gap_dual_lp.py 200 400 800 1600                             247 s    logs/gap_dual_lp.log
python -B scripts/model_stability.py                                            1 s    logs/model_stability.log
```

Times are wall-clock, to the second. Only `lemma_checks.py` uses random
numbers; the seed is printed. Each script was run at least twice in its
final form: the logs are identical byte for byte, except the solver time
printed by `gap_dual_lp.py` (between `214 s` and `220 s` at `N = 1600`).
The LP solution may differ at the `1e-9` level with another scipy.

Repository checks on this branch, 2026-12-21:

```text
python -m pytest -p no:cacheprovider -o addopts=""       149 passed, 6 skipped, 4 subtests passed (66 s)
whitespace check of the new files (script)               no trailing blanks, no tabs, no carriage returns, final newline
git status --short                                       ?? research/cstar_structure_2026-12/
```

`sha256` of the files as stored by git (LF line ends):

```text
cb80ee342462b6a715f01ab28757c51b6b1a47cd3a09f9b2ea5fccd8fc4d6e2b  scripts/common.py
00779b28e92bb80c24248ace56514bca8c3616268ec7d647a9fad3912983d92a  scripts/dual_structure.py
9e27500141062aefb5e255bd04de4e35c99a95c450b841ef9d50b2120dea0179  scripts/gap_dual_lp.py
8531c1ab280a4cadc75213afa06d2fcb242d2e47fa9543becebcecc3e0bbfeb1  scripts/lemma_checks.py
31fb28a32d7d0bcc899930d89277741120f7cb5b06585d7d7a9dffd24d25c5b8  scripts/model_stability.py
fbe86863aaea31efca076b33990b6f2a00ee911aadca0fabe244f5467a013f85  scripts/model_value.py
cea57751cf41da2ae09da628511cbfcb2029b1cfc39d9ba7879bd85e98ac2959  scripts/model_words.py
325da9e3b7794141ed9877256375db5c4cf59cb61da29244fb5585bdcdb54b09  scripts/primal_structure.py
02a6642da61171584d5637a760674c2dd255bc3b5f98c00317ea1e3ffb51a4af  logs/dual_structure.log
adb1f0574f875f409fb26c060f4bbb2ec2325c3a9e90c198880fc83e55b0cd4f  logs/gap_dual_lp.log
37c68a45390121498e48650775848087c226e922144b5074da8f67b81015f246  logs/lemma_checks_seed20261221.log
d712112c66c45a3a56936a367736d82751be44615f58e6f99663431ec2bd8be7  logs/model_stability.log
2176ac68dd67ded3dd8bb602573e5e6d9d7bddbfc3c0b0a513ae69d0c1b479a0  logs/model_value.log
2325a4037c74b2f36b1b6bb8ce5e9220d463c9fc42e702c35971a9508fb2d03a  logs/model_words.log
eec0690f00cb23bb19aa4568de17b14b08ee04a9b3093cace51cebe8a582723a  logs/primal_structure.log
```

## 11. Next atomic task (one)

Certify the lower bound of Proposition G: rational potentials `(a, R)` from
the float LP, and an exact verifier of (G) for at most two hosted points
and of `S_int >= D_end`, by subdivision as in the December 18 verifier.
Target: a lower endpoint near `0.1408618`. The task includes an adversarial
reading of Lemma S and Propositions S and G, on which it rests.
