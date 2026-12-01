# RECHECK_P2 — independent recheck of the certified claims left out of the last proof check

Date: 2026-12-01. Checkout: `scratchpad\wt\p2` at `b999f9f` (read-only; nothing modified, nothing committed).
Manuscript: `paper_assets\journal_p2_sidma\` (`main.tex`, `sections\*.tex`, `numbers.tex`, `supplement.tex`).
All scripts and logs are in this folder (`scratchpad\recheck_p2\`). Python: `python.exe of CPython 3.14.3` (below `PY`), python-flint 0.9.0, Arb precision set explicitly in every script.

Own verdict (sections 1–6) was written before any existing checker was opened or run. Section 7 compares with the existing checkers afterwards.

## 1. Verdict table

| # | Claim (location) | Verified | Method | Margin | Script / command (cwd = this folder) |
|---|---|---|---|---|---|
| 1a | `C_* < 0.140958576058` (abstract `main.tex:26`; Prop. `prop:cert-upper` `main.tex:115-144`; `numbers.tex:3`) | **Y** | Exact integers: 3200 integer positions, D = 3200·10^12, all 5 118 400 pairs `m²(X_i−X_j)² ≥ ijD²`, H = max−min = 4 531 424 532 506 678 377 as printed; exact rational `(H/D+1) < B·m·π_lo` with own Machin lower bound for π | value 0.140958576057463454728…; B − value = 5.365·10⁻¹³; B is the least 12-digit decimal above the value | `PY check_upper.py <certs>\p1_n03200.json 1 3200 "m*10^12" 4531424532506678377 0.140958576058` → `log_upper_p1.txt` |
| 1b | `C_2 < 0.088581212993` (abstract `main.tex:30`; Prop. `prop:cert-upper`; `numbers.tex:4`) | **Y** | Same; D = 3200², pairs `m²\|X_i−X_j\| ≥ ijD` (i.e. `\|X_i−X_j\| ≥ ij`), H = 9 108 638 531 | value 0.0885812129921393516…; B − value = 8.606·10⁻¹³; least 12-digit ceiling | `PY check_upper.py <certs>\p2_n03200.json 2 3200 "m^2" 9108638531 0.088581212993` → `log_upper_p2.txt` |
| 1c | Four-block cost "lies in [0.14191330499527, 0.14191330499528]" (Remark, `main.tex:146-154`) | **Y** for the integral; transfer theorem `C_* ≤ C(μ)` of the cited paper **not** rechecked | Arb, two independent rigorous quadratures (own Taylor models with Lagrange remainder; `acb.integral` with analytic flags); branch switches isolated by certified bisection | C(μ) = 0.14191330499527290491831545869715500 ± 3.2·10⁻³⁶; distance to the nearer printed end 2.9·10⁻¹⁵ | `PY check_block.py` → `log_block.txt` |
| 1d | `1/(6π) ≤ C_2` (Cor. `cor:profile-powers`, `words.tex:121-133`; `main.tex:158`) | **Y** | Hand: ∫₀¹ t(1−t) dt = 1/6; rearrangement argument of Cor. `cor:profile-adjacent` read and checked | exact | — |
| 2 | `liminf R_2^*(n)/n³ ≥ (434+4√2)/(1587π)` (Theorem SM13.1, `sections\square_lower.tex`; article bracket `main.tex:160-164`, abstract) | **Y** (proof re-derived line by line; no gap found) | Hand derivation; every algebraic identity re-proved symbolically (sympy exact) and by exact rational evaluation; closed form in exact Q(√2); exhaustive exact test of the finite inequality over all cyclic orders for n = 5..9; Arb enclosure of the endpoint | endpoint = 0.08818344249280363174952836…; printed "approximately 0.08818344" is a truncation (below the true value: safe for a lower endpoint); bracket width 3.9777·10⁻⁴ | `PY check_square_lower.py` → `log_square_lower.txt` |
| 3 | Worked LP example k = r = 6: spans 30, 36, 79; λ₆,₆ = 37/162; dual 648y = (−9,−8,13,40,52,60); bracket 5/(81π) ≤ C_2 ≤ 32/(81π); Table rows (4,4): 7/32, (6,4): 41/216 (`sections\worked_lp_example.tex`) | **Y** | Exact integers/Fractions on all k^r words: primal feasible, dual feasible on all 46 656 words (tight on 65), primal = dual = 37/162 (weak duality ⇒ optimal). Rows (4,4), (6,4), (6,6): own optimal primal/dual pair found (SciPy float proposal) and certified exactly | exact equality | `PY check_lp.py` → `log_lp.txt` |
| 4 | Consistency of printed numbers (article vs supplement vs artifacts vs quoted external numbers) | **Y**, no discrepancy | Text comparison + exact/Arb relations (25 checks) | — | `PY check_consistency.py ..\wt\p2` → `log_consistency.txt` |

`<certs>` = `..\wt\p2\paper_assets\line_upper\certificates`. SHA-256 of the two certificates checked: `p1_n03200.json` `2c27bf20…8bb4a836`, `p2_n03200.json` `9fd0f928…4c373e04`.

## 2. Statements quoted and hand-checked derivations

### 2.1 From a finite placement to a bound on the limit (claim 1)

Quoted (`main.tex`, Prop. 6.1 / `prop:cert-upper`): "The leading coefficients for consecutive integer radii and for square radii satisfy, respectively, C_* < 0.140958576058, C_2 < 0.088581212993." Proof: "Write Q_p(t)=t^p and C_1=C_*. Lemma `lem:profile-copy` and Corollary `cor:profile-powers` give π C_p = inf_{m≥2}(b_m^{Q_p}+1)/m … Take m=3200 … For every i<j, integer comparisons give m²(X_i−X_j)² ≥ ijD² for p=1 and m²|X_i−X_j| ≥ ijD for p=2. Thus X_i/D realizes all required separations and b_m^{Q_p} ≤ H/D."

Chain checked by hand (M = 1, N_n = n^p, marks a_{n,i} = (i/n)^p = Q_p(i/n)):

1. Cosine law (`eq:theta`): sin²(θ/2) = uv/((R+u)(R+v)), tan²(θ/2) = uv/(R(R+u+v)). Correct.
2. Lemma `lem:closing` (b ≤ B ≤ b+M; a gap M joins placements). Correct: √(a_i a_j) ≤ M.
3. Lemma `lem:profile-squeeze`: 2√(uv)/(R+N M) ≤ θ_R ≤ 2√(uv)/R; scaling gives b/(πn) − M/n ≤ R_n/(N_n n) ≤ (b+M)/(πn). Both directions re-derived; the upper one holds with equality of the scaled arc requirement at R = N(b+M)/π.
4. Lemma `lem:profile-copy`: q = ⌈m/n⌉ copies joined by gaps M have span q(b_n+M) − M; discard d = nq − m smallest; the i-th remaining mark has argument ⌈(i+d)/q⌉/n ≥ i/m because m(i+d) − nqi = d(m−i) ≥ 0; decreasing marks keeps feasibility. Hence limsup b_m/m ≤ (b_n+M)/n for every n ≥ 2 and lim b_m/m = inf_{n≥2}(b_n+M)/n. Correct.
5. For power radii the marks are exactly the quantile sample, so only 3 and 4 are needed: lim R_p^*(n)/n^{p+1} = lim b_n^{Q_p}/(πn) = inf_m (b_m^{Q_p}+1)/(πm). Any feasible placement of the m marks gives C_p ≤ (span+1)/(πm).
6. Separation rule: √((i/m)^p (j/m)^p) is √(ij)/m for p=1 and ij/m² for p=2; with coordinates X_i/D these are exactly the two printed integer inequalities.
7. Direction of rounding: (H/D+1)/(πm) < B is implied by (H/D+1) < B·m·π_lo with π_lo < π. π_lo, π_hi are exact rationals from Machin's formula with 80/81 terms of each alternating arctangent series (lower/upper partial sums), width 2.9·10⁻¹¹⁴, cross-checked against Arb at 512 bits.

The certificate satisfies exactly these hypotheses: one integer coordinate per label 1..m, all pairs (not neighbours only), D and H as printed. Tight pairs: 7 for p=1 (pairs with ij a perfect square, e.g. (32,1682)), 3199 for p=2. The `order` field equals the labels sorted by position (not needed by the proof).

### 2.2 Square-radius lower bound (claim 2, Theorem SM13.1)

Quoted: "Let R_2^*(n) be the infimum of the feasible central radii for the outer radii 1²,…,n². Then liminf R_2^*(n)/n³ ≥ (434+4√2)/(1587π)."

Re-derived steps (all confirmed):

- Nonoverlap + cosine law: 4(R+u²)(R+v²) sin²(d/2) ≥ 4u²v², so d ≥ 2 sin(d/2) ≥ 2uv/√((R+u²)(R+v²)) ≥ 2uv/(R+n²). Summing the clockwise gaps of an induced cycle with ≥ 3 labels: P(D) ≤ π(R+n²). 2 ≤ r ≤ n−2 guarantees |D_r| ≥ 3.
- P(D_r) = P_{r,n} + Σ Δ_e: uv = Δ − u²/2 − v²/2 + S(u+v) − S²/2; each vertex in two edges; the leftover S Σx − |V| S²/2 vanishes exactly because S = n+r.
- Restoring t: increment A_t = t(u+v) − uv = t² − (u−t)(v−t).
- Original edge: Δ + λA_t − G_λ(t) = λ(u−v)²/4 + ((2−λ)/4)(w − 2(S−λt)/(2−λ))² ≥ 0 (G is exactly the constant left by completing the square in w).
- Non-original edge: an edge of D_{t+1} with both endpoints ≥ r is an edge of D_r, so a non-original edge has an endpoint in (t, r−1]; maximising (u−t)(v−t) gives A_t ≥ (S−1)t − n(r−1); the printed identity for λ((S−1)t − n(r−1)) − G_λ(t) holds and every term is ≥ 0 for t ≤ r−1 ≤ n.
- Convex combination: coefficient of A_t for s_i ≤ t < s_{i−1} is λ_i; each Δ_e has total coefficient 1 and is used at most once; G_λ(t+1) − G_λ(t) = λ(2S − λ(2t+1))/(2−λ) ≥ 0 since 2t+1 < 2S. This gives (eq:square-finite).
- Asymptotics: β_0 = α, s/4 < β_i < s/3, λ_i = 4 − s/β_i ∈ (0,1) decreasing; p(α) = (1−α)(α²+4α+1)/6; G/n² → (λβ)²/2 = A²x²/2; Σ(x_{i−1}−x_i)x_i² = k(2k+1)/(6(k+1)²) → 1/3; p(α)+A³/24 = (23α³−39α²+21α+3)/24.
- α = (13−2√2)/23 is the critical point of the cubic in (1/3,1/2) (the other root (13+2√2)/23 > 1/2), and the value is exactly (434+4√2)/1587 (checked in exact Q(√2) arithmetic).
- C_2 is the limit of the same sequence (Cor. `cor:profile-powers`), so the liminf bound is a bound on C_2.

Machine support (`log_square_lower.txt`): 10 identities exact in sympy, 4 of them again at 2000 random rational points with own Fraction code; closed form exact; exhaustive exact test of Σ c_i P(D_{s_i}) ≥ P_{r,n} + Σ(s_{i−1}−s_i)G_{λ_i}(s_i) over all cyclic orders for n = 5,6,7,8,9 with 13/20/23/19/11 parameter instances (min slack 203/258, 1, 93/148, 99/52, 907/186, all ≥ 0). The finite inequality evaluated with exact rationals gives certified R_2^*(n)/n³ ≥ 0.08382 (n=200), 0.08774 (2000), 0.088134 (20000), 0.0881768 (200000), all below the limit value 0.0881834, and at n = 3200 the certified finite lower bound 0.0879035 is below the witness upper bound 0.0885812 for the same n.

The exhaustive test is a falsification test for small n; the all-n statement rests on the hand-checked identities above.

### 2.3 Worked LP example (claim 3)

Quoted: "(w, 36ℓ(w), p_w) ∈ {(511135,30,1/6), (612326,36,1/2), (534445,79,1/3)} … y_0=0, 648(y_1,…,y_6)=(−9,−8,13,40,52,60) … The weighted mean of ℓ(w)/6 and the dual value Σ y_j both equal 37/162. Theorem `thm:profile-words` therefore gives 5/(81π) ≤ C_2 ≤ 32/(81π)."

- Types v_j = (j/6)², edges ij/36; spans from the all-predecessor recurrence: 30, 36, 79 (confirmed). Probabilities sum to 1, each index has mean count 1, objective (1/6)(30/6+36/2+79/3)/36 = 37/162.
- Dual: Σ(648y_j)c_j(w) ≤ 3·(36ℓ(w)) on all 46 656 words (tight on 65, including the three support words); value Σy_j = 148/648 = 37/162. Weak duality (multiply the dual constraints by p_w ≥ 0 and sum, using Σ_w p_w c_j = r/k) proves λ₆,₆ = 37/162.
- Theorem `thm:profile-words` (λ − M/k ≤ E ≤ λ + M/r) re-read and its two inequalities re-derived (cutting into words; batch with gaps M; replacing q zeros by q top marks costs ≤ qM). Bracket: 37/162 ∓ 1/6 = 5/81, 32/81.
- Table: own exact optima λ₄,₄ = 7/32 (dual 64y = (−1,3,5,7)), λ₆,₄ = 41/216, λ₆,₆ = 37/162 (my independently found dual equals the printed one); intervals and widths as printed; 16^16 = 2^64.
- "the path through the indices 5,3,5 already costs 30/36": 15+15 = 30; an adjacent-only chain would give 25, and with adjacent-only spans the printed dual is infeasible, so the all-predecessor rule matters and is the one used.

### 2.4 Four-block cost (claim 1c)

The SIDMA manuscript quotes the value but does not define the cost. Definition used: `paper_assets\paper_ii_journal\main.tex`, eq. (blockcost): C(μ) = (1/4π)∫₀¹ max{√t(√X+√Y), √(XY)} dt with X = A+t, Y = A+t_{j−1}+t_j−t on slab j and X = Y = 1+frac(t+α) afterwards. On every piece t/X and t/Y increase, so the active branch switches at most once; switches found in slabs 1, 2 and on the diagonal at t = (1+α)/3. Result inside the printed interval; the two neighbouring one-ulp intervals are rejected.

## 3. Discrepancies

No discrepancy affecting any claim. Remarks:

1. `main.tex:166`: "857/(3000π), approximately 0.09093052". True value 0.0909305241531…; the printed decimal is below it. It is labelled approximate and is a quoted external bound, not a certified endpoint of this paper, so nothing breaks; if it were ever used as an upper endpoint it would need 0.09093053.
2. `main.tex:146-154` (Remark): the four-block cost interval is quoted without a definition of the cost in this manuscript; the reader needs the cited paper. The numbers are right.
3. `main.tex:165`: "approximately 0.08818344" is a truncation of 0.0881834424928… (safe direction).

## 4. Negative controls

`log_controls_upper.txt` (both profiles, each rejected): one tight pair closed by one integer unit; positions of labels 1 and m swapped; whole placement shrunk by 10⁻⁹; two labels coincident; ceiling tightened by 10⁻¹² ("ceiling not certified"); printed H off by one; wrong D rule; missing label; the p=2 certificate judged with the p=1 rule. One control I had specified wrongly: the p=1 certificate judged with the p=2 separation rule passes, and that is correct (marks (i/m)² ≤ i/m and decreasing marks preserves feasibility); expectation corrected in the script. Semantic control: for n = 3..6 the p=2 certificates equal the exhaustive exact optimum (6/9, 14/16, 28/25, 50/36), and the p=1 certificates agree with a float exhaustive optimum to 4·10⁻¹³ (float, exploration only), which confirms the label-to-mark convention.

`log_square_lower.txt` part E (each rejected by the exhaustive tester): G + 1/2; 5St instead of 4St; G without the −2λt² term.

`log_lp.txt` part 2 (each rejected): 648y_6 = 61; 648y_1 = −8; y_0 = 1/6480; span 29 instead of 30; probabilities (1/3,1/3,1/3); corrupted word; adjacent-only span model.

`log_block.txt`: printed interval shifted by one unit in the last place, either way, rejected.

## 5. What remains unverified or trusted

- The transfer theorem C_* ≤ C(μ) for the four-block construction (cited paper, arXiv:2609.13630v3 and its S2). Only the value of the integral was rechecked.
- The square-radius finite inequality for all n is a hand-checked proof; machine exhaustion covers n ≤ 9 only.
- Theorem `thm:profile-law` in full generality (weak convergence of arbitrary arrays) was not rechecked; it is not needed for the power profiles, whose marks are exactly the quantile sample.
- The external Ringmin-squared source: only that the numbers quoted from it ((22)–(23), (434+4√2)/(1587π), 857/(3000π)) match the pinned copy in `independent_check\p2_squared\source\ALL_N_LOWER_BOUND.md`; its content was not reviewed.
- The compiled PDFs were not compared with the TeX sources.
- The lower endpoint 0.1405694688 for C_* (Proposition `prop:lower`, S1) was out of scope here; only its printed digits were compared between article and supplement.
- Smaller certificates (n = 200..1600) are not used by the paper and were not checked.

## 6. Files

`check_upper.py`, `controls_upper.py`, `check_square_lower.py`, `check_lp.py`, `check_block.py`, `check_consistency.py`; logs `log_upper_p1.txt`, `log_upper_p2.txt`, `log_controls_upper.txt`, `log_square_lower.txt`, `log_lp.txt`, `log_block.txt`, `log_consistency.txt`.

## 7. Comparison with the existing checkers (run after the verdict above)

The existing checkers were not read at any point; they were only executed, after sections 1–6 were written, with `-B` so that no bytecode is written into the checkout (`git status --short` empty afterwards). Output in `log_existing_checkers.txt`.

| Existing checker (cwd) | Its result | My result |
|---|---|---|
| `paper_assets\line_upper\verify_line_certificate.py certificates/p1_n03200.json` (`-B -I -S`) | PASS, pairs 5118400, span 4531424532506678377/3200000000000000, B 140958576058/10^12 | same pairs, span, D, ceiling |
| same, `p2_n03200.json` | PASS, pairs 5118400, span 9108638531/10240000, B 88581212993/10^12 | same |
| `independent_check\p2_lp_example\check_example.py` | rows 7/32, 41/216, 37/162 with the printed intervals and widths | same (own certificates) |
| `independent_check\p2_squared\check.py` | lower endpoint in [0.088183442492803631749528358531, …532]; 857/(3000π) in [0.090930524153169535169288923473, …474]; 1/(6π); PASS | 0.08818344249280363174952836 ± 1.5·10⁻²⁷; 0.09093052415316953516928892 ± 3.5·10⁻²⁷; consistent |
| `paper_assets\line_upper\block_antiderivatives.py` | RATIONAL_BLOCK_ARB 0.14191330499527 0.14191330499528 | C(μ) = 0.141913304995272904918… inside |
| `paper_assets\line_upper\verify_block_subdivision.py` (`-B -I -S`) | [0.1419133048777, 0.1419133051216] | inside |

No disagreement between the existing checkers and this recheck.
