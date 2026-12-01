# Independent referee report: the seam-onset law

Reviewed on 2026-12-01. Read-only on the repositories; all code and logs are in this
directory. Sections 1-6 (verdicts and evidence) were written before any existing
generator, verifier, log or control was opened; Section 7 records the comparison
made afterwards.

Objects reviewed

- Manuscript: `wt/p1/paper_assets/journal_p1_jogo/main.tex` (worktree branch `fable/final-p1` @ `9c973a8`), Sections 3 and 5, Appendix A.
- Item A: `wt/r25/research/fable_sprint_2026-11/NOTE_SEAM_ONSET_CERTIFICATE.md` and `seam/seam_certificate.json` (18,910 records).
- Item B: `wt/p1/research/SUPNICK_SEAM_SEQUENCES.md` and the notes it depends on: `FIXED_K_SUPNICK_SEAM.md`, `RADIUS6_SEAM_ONSET.md`, `RADIUS4_SEAM_ONSET.md`, `RADIUS5_SEAM_ONSET.md`, and Section 5 only of `EVENTUAL_SUPNICK_SEAM_ONSET.md`.

## 1. Verdict table

| Item | Verdict | One-line reason |
|---|---|---|
| A. Finite claim, `1 <= k <= 5000` | **ACCEPT** (computer-certified finite result, conditional on `thm:seam` part 2 as the note says) | Recomputed from scratch for all 5000 `k` with Arb at 128 bits: the sign change of the deficit is at `8`, `4k+5` (`2<=k<=5`), `4k+6` (`6<=k<=5000`); all 18,910 certificate records re-certified; no disagreement. |
| B. All-`k` theorem (`SUPNICK_SEAM_SEQUENCES.md`) | **ACCEPT** (exact theorem; minor editorial remarks only) | Every step re-derived by hand, every algebraic and rational gate recomputed exactly, every intermediate inequality stress-tested with certified balls for `6 <= k <= 5000`; no error or gap found. It proves the manuscript's `s_k`. |
| C. Manuscript sentence | **(i) exact theorem for all `k`: ACCEPT-WITH-REQUIRED-CHANGES** | The law is proved, but not by what the manuscript currently contains: Appendix A proves `k<=3` only. The sentence is justified only with the attribution in Section 5 below and with the proof for `k>=4` shipped with the paper. |

Claim classification

| Claim | Class |
|---|---|
| `s_1=8, s_2=13, s_3=17` | exact theorem (manuscript Appendix A.6; tables re-verified exactly here) |
| `s_4=21, s_5=25, s_6=30` | exact theorem (rational bridge tables of the three notes re-verified exactly here) |
| `D_5(k+1)<D_5(k)`, `D_6(k+1)>D_6(k)` for all `k>=6` | exact theorem (note B, sections 1-6) |
| `s_k=4k+6` for all `k>=6` | proved corollary of the two lines above and `thm:seam` part 2 |
| `Delta_{k,m_k-1} > 0 > Delta_{k,m_k}` for `1<=k<=5000` | computer-certified finite result, independently reproduced here |
| `s_k=m_k` for `1<=k<=5000` from the certificate | proved corollary of the finite result and `thm:seam` part 2 |
| `s_k=4k+6` for `k>=4325` via `EVENTUAL_SUPNICK_SEAM_ONSET.md` (Corollary C of the certificate note) | **not reviewed here** beyond its Section 5 identity |

## 2. The definition under test

Manuscript, Section 3 and Appendix A.1-A.5:

- Order: `sigma_{k,n}` is the rank cycle `sigma*_N` (`N=n-k+1`, lists `A`, reversed `B`, then `N`) with rank `i` replaced by `k+i-1`.
- Pair: the two neighbours `n-1`, `n` of `k`.
- Inequality: `Delta_{k,n} = theta(n,k)+theta(k,n-1)-theta(n,n-1)` at `R=R_{k,n}`, the root of `C_{k,n}(R)=2 pi`; the order is feasible at the chain root iff `Delta >= 0`. Failure is the **strict** inequality `Delta<0`; `Delta=0` is a feasible tangency.
- Quantifier: the theorem says `Delta<0` for all `n>=s_k`, and `Delta>0` for `k+2<=n<s_k` except possibly `Delta=0` at `s_k-1`. Appendix A.5 defines `s_k` as the first integer with `D_{k,n}=R_{k,n}-T_{k,n}>0`. Hence `s_k = min{n>=k+2 : Delta_{k,n}<0}`, and persistence for all larger `n` is part of the theorem, not of the definition. `FIXED_K_SUPNICK_SEAM.md` and note B use the same `s_k`, the same edge lists (A.5) and the same `T_{k,n}`.

What an onset certificate must show: `Delta_{k,s_k}<0` and `Delta_{k,n}>=0` for every `k+2<=n<s_k`. I read the proof of `thm:seam` part 2 (Appendix A.2 Lemma A.1, A.5) line by line and found it correct:

- (A.12)-(A.13) and the sign identity (A.15): re-derived.
- `P_{4k}(0)>1/k>P_{4k+1}(0)`, so `Delta>0` for every `R>0` when `n<=4k`: correct.
- minus root (A.16), extraneous plus root: correct.
- `T_{k,n+1}<T_{k,n}`: correct. `R_{k,n+1}>R_{k,n}` by the edge matching of Lemma A.1: re-derived for both parities.
- The edge lists (A.5): re-derived from the rank rule for general `N` (the low/high entries of `A` and `B` alternate, their counts differ by at most one, the junction is the central edge for even `N` and the last lower-sum edge for odd `N`), and checked against the rank rule for every `3<=N<=16000`.

Consequently `Delta_{k,m-1} > 0 > Delta_{k,m}` with `m-1>=4k+1` implies `s_k=m` with no equality case. The finite certificate itself covers the two indices `m_k-1`, `m_k` for every `k<=5000` and the whole window `k+2<=n<=4k+60` only for `k<=60`. For `k>60` the signs at `n<m_k-1` and all signs at `n>m_k` (and, for every `k`, at `n>4k+60`) come from `thm:seam`, exactly as the note's Corollary B and its Section 4 say. The certificate does not, and cannot, cover persistence for all `n`.

## 3. Item A: evidence

Scripts (all mine; Python `pythoncore-3.14-64\python.exe`, python-flint 0.9.0, numpy 2.4.3, sympy 1.14.0):

| Command (run in this directory) | Log | Result |
|---|---|---|
| `python a1_onsets_arb.py 5000 300 300 14 a1_full.json` | `a1_full.log`, `a1_full.json` | 262,750 pairs `(k,n)`; 5000 onsets; `law_mismatches: []`; `bad: []`; 385 s |
| `python a3_check_certificate.py ..\wt\r25\research\fable_sprint_2026-11\seam\seam_certificate.json a1_full.json 14` | `a3_check_certificate.log` | 18,910 records re-certified; 0 failures; 0 disagreements with my run; coverage exactly as claimed |
| `python a2_onsets_integer.py 400 40 10` | `a2_onsets_integer.log` | Arb-free check, `k<=400`, 7,980 pairs; no violation |
| `python b4_structure_checks.py a1_full.json` | `b4_structure_checks.log` | monotonicity of `R` and `D` in `n`, (A.5) for all `N<=16000` |

`a1_onsets_arb.py`. For every `1<=k<=5000` and every `n` in `[4k+1,4k+8]`, and additionally for every `k<=300` and every `k+2<=n<=4k+300`:

1. builds the cycle from the manuscript's rank rule; checks that it is a cyclic arrangement of `k..n`, that the neighbours of `k` are `n-1,n`, and that the edge set equals (A.5);
2. takes a float64 Newton root (exploration only, untrusted) and certifies with Arb that `C(lo) > 2 pi > C(hi)` for `lo,hi = R0(1 -+ 2^-36)`;
3. certifies the sign of `Delta` by evaluating the defining formula on the ball hull of `[lo,hi]`;
4. for `n>=4k+1` certifies `kappa>0` and the sign of `R-T`, and checks it is opposite to the sign of `Delta` (A.17); for `n<=4k` checks `Delta>0`.

Precision: `ctx.prec = 128` set explicitly in every worker. It suffices because every decision is a certified ball comparison (python-flint returns `True` only when the whole ball satisfies the inequality) and the script aborts on any undecided sign; none occurred. Margins: smallest certified `|Delta|` is `2.3738e-9` at `(5000,20006)`; the largest ratio ball radius / `|Delta|` is `8.8e-6`; the smallest certified `|C(endpoint)-2 pi|` is `2.0e-11`, against ball radii below `1e-30`.

Result: for every `k<=5000` the signs on the window are `+ ... + - ... -` with a single change, at `n=8` (`k=1`), `4k+5` (`2<=k<=5`), `4k+6` (`6<=k<=5000`). This is slightly stronger than the certificate: it certifies all of `4k+1..4k+8` for every `k` directly, and the full range `k+2..4k+300` for `k<=300`.

`a2_onsets_integer.py`. Same statement with no interval library: Python integers in fixed point at `2^-192`, directed rounding by floor/ceil division and `math.isqrt`, `theta/2 = atan z` through two half-angle reductions and the alternating Taylor series (truncation side fixed by parity), `pi` by Machin's formula in the same arithmetic, sign of `Delta` on `[lo,hi]` through monotonicity of `theta_R` in `R`. Range `k<=400`, `n` in `[4k-2,4k+8]`, full window `k+2..4k+40` for `k<=40`. Onsets identical.

`a3_check_certificate.py`. Reads the JSON as data. Header: `schema=ringmin-seam-certificate/1, kmax=5000, k_window=60, window_extra=60`, 18,910 records `[k,n,lo,hi,sign]`, no other keys, no duplicates. For every record, with my own edge construction: `0<lo<hi`; `C(lo)>2 pi>C(hi)` certified; sign of `Delta` on `[lo,hi]` certified and equal to the recorded sign; the record's bracket intersects mine. Coverage equals the claim exactly: the pair `(m_k-1, m_k)` for all `k<=5000` (signs `+,-`) and the full window `k+2<=n<=4k+60` for `k<=60` (`+` below `m_k`, `-` from `m_k` on). The count `9030 + 9880 = 18910` matches. Smallest `|Delta|` lower bound on the certificate's wider brackets: `2.3724e-9` at `(5000,20006)`; the note's `2.37e-9` is correct.

What this proves: Proposition A of the note for all `1<=k<=5000`, as a computer-certified finite result reproduced by an independent implementation; with `thm:seam` part 2, Corollary B (`s_k=m_k` for `k<=5000`, no equality case).

What it does not prove: anything for `k>5000`; and it depends on Arb for `k>400` (my integer check stops at 400, the note's stdlib check at 100).

Remarks on the note (none affects the verdict):

- A1. Header: `target=... branch review/p1-square-radii @ 91ce1cb`. The manuscript handed to me is `fable/final-p1 @ 9c973a8`; `main.tex` differs from `91ce1cb` in 23 lines. The seam statements used here are those of `9c973a8`. Update the header when the note is ported.
- A2. Corollary C leans on `EVENTUAL_SUPNICK_SEAM_ONSET.md` (`k>=4325`), which neither the sprint nor I reviewed. The route that I did review is note B. If Corollary C is kept, say that its tail is unreviewed, or replace the tail by note B.
- A3. Section 1 says the law "is a porting task for Paper I". Correct, but see Section 5: the port must carry the proof, not only the sentence.

## 4. Item B: evidence

### 4.1 Line-by-line reading

Statement: for `D_c(k)=R_{k,4k+c}-T_{k,4k+c}`, `D_5(k+1)<D_5(k)` and `D_6(k+1)>D_6(k)` for every integer `k>=6`; with `D_5(6)<0<D_6(6)` this gives `s_k=4k+6` for `k>=6`.

There is no analytic threshold `k_0` separate from a finite base range: the argument is an induction on `k` valid from `k=6`, and the base is the single bridge at `k=6`. The cases `k<=5` are separate exact bridges (`k<=3` in the manuscript, `k=4,5` in their notes). So every `k>=1` is covered by a proof, and none by a finite scan.

Section 1 (parity, identity (5)). `N=3k+c+1`, parity table correct. I re-derived (5): the sum over half-integers `x=i+1/2` of `g_x(-1/2)` runs over `sqrt(i(L-1-i))`, `k<=i<=n-1`, and counts each lower-sum edge twice plus, for odd `L`, the diagonal `(L-1)/2`; likewise `g_x(1/2)` for the upper-sum edges with diagonal `(L+1)/2`. Half the diagonals is `L/2`; the true central edge weighs `sqrt(L^2-1)/2`. Correct, including the ranges `k<=i<=k+h-2`, `k+1<=i<=k+h-1` in the even case.

Section 2. `w''=-L^2/(4w^3)` correct; `w>=sqrt(kn)>2k` on `[k,n]`; `L<=6k`, `d<=4k`, `d-1<4k` all need `c<=k`, true for `k>=6`. Midpoint error per cell lies in `[0, sup|w''|/24]`: correct, giving (6). `g_x''(m)=-(L-2x)^2/(4g^3)` correct; `g^2>=k(n-1)` (two factors `>=k` with sum `>=L-1`); `|g''|<1/(2k)`; chord defect `<= sup|g''|/8 < 1/(16k)`: correct. `eps_N<1/(2L)<=1/70<1/60`. Hence (7), with the strictness as stated.

Section 3. (8) by AM-GM and `asin z>z`: correct. (9): chord bound `J>=d(w_0+L/2)/2`, `w_0>2k+c/5`, `P`, the coefficient identity: correct. Trial radius `R_0=X+2-L/2>0`; `R_0(R_0+L-1)-X^2=(12X+9-(L-1)^2)/4>0`; all edge sums `>=L-1`; `atan z<z`: correct, so (10). `D_c-V_c=(R-X+L/2)+(S-F)/pi` gives (11); `b-a=5/2+109/(240 pi)<1909/720<8/3`, margin `11/720`. `V_c` is smooth in real `k>=6` (closed integral, `H>0`, `Z>0`), so integrating (12) over `[k,k+1]` is legitimate.

Section 4. `kappa_{k,4k+c}=t(U-2 sqrt Z)/(AB)`, `U^2-4Z=tH`, `T=k^2 AB(U+2 sqrt Z)/H`: correct. `dT/dk=(2f-tf')/t`: correct. Logic of (16): with `den>0`, `num_s>0`, `M_q>0`, the two-sided bound (14) is equivalent to `W_q>0`; correct for both `q`. Substitution (17) maps `(0,1/6)` onto `y>0`, and `B_m=p(1/6)`: correct. Leading coefficient `f_c(0)=24/(2c-1)`, i.e. `a_5=8/3`, `a_6=24/11`.

Section 5. (18) re-derived (Leibniz, symmetry `x -> L-x`, `int dx/w = 2 asin(d/L)`). `A_0'=4/sqrt(4+x)+(5/2)asin((3+x)/(5+x))`, `A_0''=x/(2(5+x)(4+x)^{3/2})`, `B_0'=x/(4(4+x)^{3/2})`: re-derived by hand. Remainders in `[0,x^3/480]` and `[0,x^2/64]`, hence (19). Series bounds for `atan` and Machin's identity: correct sides. Assembly (21), (22): signs of every term correct (upper bound of `F'` with lower bound of `T'` for `c=5`, the reverse for `c=6`); the slope signs make `k=6` the worst case.

Section 6. Induction from the radius-6 bridge; then `thm:seam` part 2 (strict increase of `D_{k,n}` in `n`, positivity for `n<=4k`) gives the full classification with no equality case. Correct.

### 4.2 Exact recomputation of every gate

| Command | Log | Result |
|---|---|---|
| `python b1_exact_algebra.py` | `b1_exact_algebra.log` | 55 gates, all pass |
| `python b3_bridge_tables.py ..\wt\p1` | `b3_bridge_tables.log` | 36 gates, all pass |
| `python b5_manuscript_bridges.py` | `b5_manuscript_bridges.log` | 18 gates, all pass |

`b1` (sympy rationals and `Fraction` only): identity (13) symbolically in `c,t`; the substitution `n=4k+c`, `t=1/k`; the derivative identity (15) modulo `s^2=Z`; for `c=5,6` the polynomials `den`, `Z`, `num_s`, `M_-1`, `M_+1`, `W_-1`, `W_+1` rebuilt from (13)-(16) and proved positive on `(0,1/6]` by **Sturm root counts** (a method different from the note's), then also by the note's own coefficients (17): degrees 8, 10, 10, 20, 20, all `B_j>0` except `B_0(W_q)=0`, exactly as in the note's table; the identities of Section 3; (18) and the primitive of `sqrt(x(L-x))` (50-digit checks at rational points, plus the hand derivation above); the rational enclosures (20) from `S_24,S_25(3/4)` and Machin; the margins (21) `=-8/3-13349/72000` and (22) `=8/3+430247/363000`.

`b3`: the tables of `RADIUS4/5/6_SEAM_ONSET.md` read as data: rows equal my cycle in cyclic order (17/18, 20/21, 24/25 edges); every `s_e^2` and every margin exact and positive; the `asin` polynomial lemmas by Sturm; totals `47493609/15625000<76/25`, `14962647891/5000000000<3`, `12564579832327/4000000000000<333/106`; lower sums `159/50`, `63/20`, `159/50 > 22/7`; threshold sides by exact squares.

`b5`: the manuscript's Tables `tab:seam2`, `tab:seam3`, `tab:seam4` and (A.19) for the six bridges of `k=1,2,3`: all entries exact.

### 4.3 Attempts to break it (certified balls)

`python b2_stress_arb.py a1_full.json` -> `b2_stress_arb.log`, "ALL IN-DOMAIN CHECKS CERTIFIED". Using my own root enclosures for `n=4k+5,4k+6`, every `6<=k<=5000`:

| Inequality | Smallest certified slack | Where |
|---|---|---|
| (7) `S>F-4/15` / `S<F+3/16` | 0.294 / 0.152 | `k=6,c=5` / `k=4979,c=5` |
| (9) `12X+9>(L-1)^2` | 321.7 | `k=6,c=5` |
| (10) lower / upper | 1.021 / 1.428 | `k=6,c=6` / `k=5000,c=5` |
| (11) `D-V>a` / `D-V<b` | 1.117 / 1.476 | `k=6,c=6` / `k=4999,c=5` |
| (1) `D_5(k)-D_5(k+1)>0` | 3.41 | `k=6` |
| (1) `D_6(k+1)-D_6(k)>0` | 4.05 | `k=6` |
| `D_5(k)<0` / `D_6(k)>0` | 0.581 / 24.85 | `k=6` |

Derivative bounds at 12,830 real points (`k=6+j/64` up to 206, and `k` up to `5e12`, 256 bits, `dT/dk` differentiated by hand from (A.16), not from (15)): (14) slack `>=0.122` (tends to `1/8` as `k` grows); (19) `0<=e`, `3/320-e>=0.0023` at `k=6,c=6`; (12) `-8/3-V_5'>=0.319`, `V_6'-8/3>=1.327`, both at `k=6`. The proved margins are the tightest at `k=6`, where the note evaluates them; nothing degrades for large `k`. Outside the domain the statement really fails: `D_5(k)-D_5(k+1)` is not positive at `k=1,2`, consistent with the domain `k>=6` and with `s_k=4k+5` for `k<=5`.

Also certified (`b4`): `R_{k,n}<R_{k,n+1}` on 257,750 consecutive pairs; `D_{k,n}<D_{k,n+1}` on 122,600 pairs with `n>=4k+1`; identity (5) on 170 cases of both parities; `kappa_{k,4k}<0<kappa_{k,4k+1}` and increase in `n`.

What these computations prove and do not prove: `b1`, `b3`, `b5` are exact and are part of the proof (they are the finite gates the note delegates to a checker). `b2`, `b4` are rigorous at the tested indices only; they are falsification attempts, not premises. The all-`k` statement rests on the written argument of Sections 1-6 of the note, which I checked by hand.

### 4.4 Errors, gaps, misstatements

No mathematical error and no gap found. Editorial remarks:

- B1. Section 5, (19): at `c=6,k=6` the bound `[c^3/480+c^2/64]/(pi k^2)` equals `3/320` exactly when `pi` is replaced by `3`. The strict `<3/320` therefore holds only through `pi>3`. Say so, or write `<=`; the final margins are unaffected.
- B2. Section 4: state explicitly that (14) is for every **real** `k>=6` (`0<t<=1/6`); Section 6 integrates over real `k`.
- B3. Section 2: state the hypothesis actually used, `c<=k` (for `L<=6k`, `d<=4k`, `d-1<4k`).
- B4. Dependencies: the note cites `FIXED_K_SUPNICK_SEAM.md`, whose Lemma 1 uses Supnick optimality; the manuscript's Lemma A.1 proves the same growth by edge matching without it. When ported, cite Appendix A, so that the seam law does not depend on the imported tour theorem.
- B5. `RADIUS4_SEAM_ONSET.md` uses `pi>76/25` (inscribed octagon); correct, noted only because the other notes use `3` or `333/106`.

Not verified: the asymptotic estimates, limiting constant and cutoff of `EVENTUAL_SUPNICK_SEAM_ONSET.md` (not a premise of note B; only its Section 5 identity is, and I re-proved it); `RADIUS1/2/3_SEAM_*.md` (superseded for this purpose by manuscript Appendix A.6, verified in `b5`); `RADIUS7..10` notes (redundant). This is a careful human-style reading plus exact recomputation, not a proof-assistant formalisation.

## 5. Item C: what the manuscript may say

Answer: **(i)**, with conditions. The law is an exact theorem for all `k`. It is not proved by the manuscript as it stands: Appendix A stops at `k=3` and says so ("The proof does not assert the absence of equality for every `k>=4`, nor give an explicit formula for their onsets"). A sentence that attributes the law to `thm:seam` or to Appendix A would be false. If the proof for `k>=4` cannot be shipped with the paper, only (ii) is justified.

Justified wording as a theorem (requires the changes below):

> For every integer `k>=1`, the first seam failure of `sigma_{k,n}` at its chain root is `s_1=8`, `s_k=4k+5` for `2<=k<=5`, and `s_k=4k+6` for every `k>=6`; moreover `Delta_{k,n}>0` for `k+2<=n<s_k` and `Delta_{k,n}<0` for `n>=s_k`, so no integer equality case occurs. For `k<=3` this is proved in Appendix A.6. For `k=4,5,6` it follows from part 2 and the exact rational bridges `R_{4,20}<50<T_{4,20}`, `T_{4,21}<50<R_{4,21}`; `R_{5,24}<75<T_{5,24}`, `T_{5,25}<75<R_{5,25}`; `R_{6,29}<211/2<T_{6,29}`, `T_{6,30}<211/2<R_{6,30}`. For `k>=7` it follows by induction from the strict monotonicity in `k` of `R_{k,4k+5}-T_{k,4k+5}` (decreasing) and `R_{k,4k+6}-T_{k,4k+6}` (increasing) for `k>=6`. These proofs are given in the supplementary material [files below]. An independent interval-arithmetic computation confirms the law for all `k<=5000`.

Justified fallback wording, if the supplement is not shipped (ii):

> A rigorous interval-arithmetic computation shows `Delta_{k,m-1}>0>Delta_{k,m}` with `m=8` for `k=1`, `m=4k+5` for `2<=k<=5` and `m=4k+6` for `6<=k<=5000`; by Theorem `thm:seam` these are the onsets `s_k` for all `k<=5000`, with no equality case. We do not prove a formula for larger `k` here.

Files a reader must be pointed to

- Proof, `k>=6` induction: `research/SUPNICK_SEAM_SEQUENCES.md` (repository of the paper), with its exact gate checker `ops/TASK-20260904__seam_sequence_monotonicity/check_exact.py`.
- Proof, bridges: `research/RADIUS4_SEAM_ONSET.md`, `research/RADIUS5_SEAM_ONSET.md`, `research/RADIUS6_SEAM_ONSET.md`.
- Fixed-`k` persistence: manuscript Appendix A (`research/FIXED_K_SUPNICK_SEAM.md` is the same theorem).
- Finite certificate: `research/fable_sprint_2026-11/NOTE_SEAM_ONSET_CERTIFICATE.md`, `research/fable_sprint_2026-11/seam/seam_certificate.json`, `seam/seam_verify.py`. These live on a different branch (`r25` worktree, `ea59847`) from the manuscript; they must be in the archive the paper cites.

Required changes if wording (i) is adopted

1. Ship the proof for `k>=4` with the paper: note B (Sections 1-6) and the three bridge notes, as a new appendix or as supplementary material cited in the sentence. A citation to an unarchived repository path is not enough for a theorem.
2. Do not write that `thm:seam` or Appendix A "proves the onsets" for `k>=4` unless the proof text is transposed there. Affected places: abstract (line 48), introduction (line 81), section title (line 253), theorem statement (lines 269-273), Table `tab:onsets` (add `k=4,5`: `21, 25`; `k>=6`: `4k+6`), the paragraph after the table ("Six rational bridges settle the three strict onsets"), caption of `fig:deficits` (line 602), Appendix A part 3 and the sentence after it (lines 738-748).
3. Keep the scope sentence (line 551): the law concerns one fixed cyclic order at its chain root. It says nothing about `R*(n)`, global optimal orders or floating disks.
4. Classify separately in the text: the theorem (all `k`), and the computation (`k<=5000`) as an independent check, not as a premise.
5. In the ported proof apply remarks B1-B4.

## 6. Could not verify

- `EVENTUAL_SUPNICK_SEAM_ONSET.md` beyond Section 5, hence Corollary C of the certificate note.
- The equality of the manuscript at `91ce1cb` (named in the certificate note) with the one reviewed (`9c973a8`): 23 lines of `main.tex` differ; not examined.
- Arb's own correctness for `400<k<=5000` is trusted (an Arb-free integer check covers `k<=400`).

## 7. Comparison with the existing verifiers (done after Sections 1-6 were written)

Only after the verdicts above were fixed did I open and run the existing verifiers (read-only, `python -I`, output redirected into this directory; `git status --short` is empty in both worktrees afterwards). I did not adapt any of their code.

| Existing verifier | Log here | Its result | Agreement with my results |
|---|---|---|---|
| `wt/r25/.../seam/seam_verify.py seam_certificate.json --jobs 12` | `z_existing_seam_verify.log` | ALL PASS, 18,910 records at 128 bits, onsets for `k<=5000`, windows for `k<=60`, smallest `|Delta|` `2.372e-09` at `(5000,20006)` | identical to `a3_check_certificate.log` (same count, same minimum, same onsets) |
| `wt/r25/.../seam/seam_verify_stdlib.py seam_certificate.json` | `z_existing_seam_verify_stdlib.log` | ALL PASS, `k<=100`, exact rationals | consistent with `a2_onsets_integer.log` (`k<=400`) |
| `wt/p1/ops/TASK-20260904__seam_sequence_monotonicity/check_exact.py` | `z_existing_check_exact.log` | `exact_sequence_gates=PASS`; degrees 8/10/10/20/20, positive-coefficient counts 9/11/11/20/20, origin zero only for the two margin polynomials | identical to the table rows recomputed in `b1_exact_algebra.log`; my Sturm counts give the same sign conclusions by a different method |

The note's description of its verifiers (Section 3 of the certificate note) matches what the scripts print. I did not read `seam_generate.py`, the sprint logs, or `controls/`; the tamper controls are therefore not assessed. The comparison changes no verdict.
