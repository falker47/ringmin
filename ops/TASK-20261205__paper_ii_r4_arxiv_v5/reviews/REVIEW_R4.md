# Independent review of the revision 4 diff of Section 5

Date: 2026-12-05. Reviewer: a Claude agent started with a fresh context. It
received the command that prints the diff of `sections/rate.tex` and
`independent_check/p2_rate/check.py` against `main`, the article sources
for the definitions and a list of questions. It was not given the
conclusions of this task, and it was told not to read `ops/`, `research/`
or earlier review reports. The report below is its text. The only edit
replaces the absolute path of its scratch folder.

---

## Scope
I compared `paper_assets/journal_p2_sidma/sections/rate.tex` and `independent_check/p2_rate/check.py` with `main`, read the whole new `rate.tex` and took the definitions from `law.tex`. I checked the example independently with exact integers in scratch scripts outside the repository. Running `python -I -S -B independent_check/p2_rate/check.py` prints all PASS lines and exits 0.

## Findings per changed sentence
1. **Lemma 5.4, "Every block of F_l has r2^{-l} points…": CORRECT.** It justifies both Σz_J = 0 and H_l = \|d^(l)\|2^l/r. F_0 is well defined because (r/k) divides q.
2. **"If the support is nonempty… in every case Φ_l ≤ k−1": CORRECT.** Each f_J is in [0,1), Φ_l is an integer and the support has at most k blocks. An empty support gives 0 ≤ k−1. For k = 1 this forces Φ_l = 0, which is consistent.
3. **"at most one support block per type": CORRECT.** Unit vectors are independent only if their types differ, so h_J = d^(ρ)_j is an integer.
4. **The C_l telescoping: CORRECT BUT NEEDS A WORD.** The bound Σm_J ext(J) ≤ C_l − C_{l+1} needs two facts: reduction gives Σh ext ≤ C_l, and splitting gives C_{l+1} ≤ Σf_J ext(J). The text cites only the first. Also, g^(l+1) is never named ("This represents d^(l+1)…"). Fix: "call these weights g^(l+1)" and "Reduction and splitting do not increase the cost". The rest is correct: d^(ρ+1) = 0 because f ≥ 0 and Φ_ρ = 0, and the telescoping gives cost ≤ C_0 and count vector d.
5. **"Since r/k is an integer, T = ⌈n/r⌉…": CORRECT.** This is the standard identity ⌈⌈x⌉/s⌉ = ⌈x/s⌉ for an integer s ≥ 1, here s = r/k with κ ≤ ρ.
6. **"1 ≤ k < √n ≤ r < 2√n and ρ < (L+2)/2": CORRECT.** We have r = 2^⌈L/2⌉, and k ≤ 2√(n/(L+2)) < √n because L > 2. For L ≥ 11, c/√2 > 1, so k ≥ 2. These are exactly the facts the three bounds that follow need. A floating-point sanity check on 2048 ≤ n < 70000, and on n near 2^e for e ≤ 39, gives a maximum ratio of 2.33.
7. **"attained for the single atom δ_M, that is, Q ≡ M": CORRECT.** Then b_n = (n−1)M and E = M for every n ≥ 2. The old wording "a single atom" failed for δ_c with c < M.
8. **The law example: CORRECT BUT NEEDS A WORD** (see Remark example).

## Statements and labels
Lines 1–86 are identical to `main`. They contain Theorem 5.1, Corollary 5.2 and Lemmas 5.3 and 5.4. No \label is added, removed or renamed; both files have the same nine labels.

## Remark example
Q_μ is 0 on (0, 49/100], M/4 on (49/100, 99/100] and M on (99/100, 1]. The sample of size 10 has counts (4, 5, 1) and the sample of size 100t has (49t, 50t, t). Zero marks impose nothing. The separations are M/4 (two marks M/4), M/2 (M/4 and M) and M (two marks M).

Hand proof of the least span:
- **N_M ≥ 2:** cut the line at the points of mark M. A segment between two such points that holds j points of mark M/4 has length at least max(M, (j+3)M/4) = M + (j−1)⁺M/4. An end segment with j ≥ 1 such points has length at least (j+1)M/4. So b ≥ (N_M−1)M + (N_q−N_M+1)⁺M/4, and this is attained.
- **N_M = 1 ≤ N_q:** b = (N_q+1)M/4.

Hence b_10 = 3M/2, b_100t = M(53t−3)/4 for t ≥ 2, E(μ) = 53M/400 and b_10 − 10E = 7M/40. All four claims check.

Three methods agree for N_q ≤ 7, N_M ≤ 4 and up to 2 zeros: the closed form, a search over integer positions (independent of the recurrence, since flooring a placement keeps it feasible) and the recurrence over all orders. Also (b_n+M)/n ≥ 53M/400 for 2 ≤ n ≤ 20000, as the infimum formula requires.

Is the one-sentence justification adequate? Not quite:
- (a) It should say "at least M/4", and cover marks M/4 outside the outer points of mark M (the first costs M/2).
- (b) b_10 has a single mark M, so the sentence does not apply to it.
- (c) It should state b_100t explicitly.

For 2 ≤ n ≤ 20000 the difference is positive exactly for n = 2,…,16 and even n from 18 to 32, with its largest value at n = 2. There b_2 = M/2 trivially and the difference is 47M/200. Using n = 2 removes point (b).

## check.py
The added R1 assertion checks T = ⌈n/r⌉ for 2 ≤ n < 700 and κ ≤ ρ ≤ 11. That is a finite instance of a general identity, which is fine.

R5 does what its docstring says for small lists. It is weaker than its PASS line suggests:
- The span M(53t−3)/4 at n = 100t, where N_q ≥ 100, is the closed form evaluated, not a search. The search covers only N_q ≤ 7 and N_M ≤ 4.
- E(μ) = 53M/400 is hard-coded, yet printed as passed.
- The docstring omits t ≥ 2. At t = 1 the formula gives 50M/4, but the true span is 51M/4.

## Other remarks
- Write "consecutive points of mark M", which keeps the paper's distinction between marks and points.
- The symbol d′ in the proof of Lemma 5.4 is introduced and never used.

## Verdict
**ACCEPT WITH CHANGES.** Required changes:
1. Lemma 5.4: name g^(l+1) and cite the splitting bound in the C_l step.
2. Remark: write "at least M/4, also outside the outer points of mark M"; justify b_10 = 3M/2 in one clause, or use n = 2 (difference 47M/200); state b_100t = (t−1)M + (49t+1)M/4.
3. `check.py`: say that the large-n span and E(μ) come from the hand-proved closed form rather than a computation, and add t ≥ 2. Optionally assert (b_n+M)/n ≥ E over a range of n.

---

# Disposition and second report

The author chose to apply the three required changes; the wording that
entered is in `sections/rate.tex` and in rows 4a and 8a–8c of
[`EVIDENCE.md`](../EVIDENCE.md). `check.py` gained the docstring notes,
the case `t = 1` and the check of `(b_n+M)/n >= 53M/400` for
`2 <= n <= 2000`. The other remarks: “consecutive points of mark M” is the
wording that entered; the unused symbol `d′` predates this revision and is
left for a later one, since no statement or step depends on it.

The same agent then received the new diff, again without the conclusions
of this task. Its second report follows, unedited.

---

## Required changes
All three are resolved, and nothing new needs changing.

1. **Proof of Lemma 5.4: resolved.** "These weights g^(l+1) represent d^(l+1)…" now names the weights. "Reduction does not increase the cost and C_{l+1} ≤ Σ f_J ext(J)" now cites both facts the step needs. At l = ρ the inequality holds trivially, since 0 ≤ 0. The telescoping is correct: total cost is at most C_0 and the count vectors sum to d.
2. **Remark: resolved.**
   - The bound "at least M/4" now also covers points of mark M/4 placed outside the extreme points of mark M.
   - b_10 has its own one-line justification.
   - The span at n = 100t is stated, with the condition t ≥ 2.
3. **check.py: resolved.** The docstring now says three things: the span for longer lists rests on the hand proof, 53M/400 is a limit and not a search result, and t ranges over 2 ≤ t < 50. It also records the t = 1 case (span 51M/4), and the PASS line matches.

## New sentences
- **"every further point of mark M/4 adds at least M/4 to the span, exactly M/4 when placed between them": CORRECT.** Cut the line at the points of mark M:
  - a segment between two of them with j points of mark M/4 has length at least M + (j−1)⁺M/4;
  - an end segment with j ≥ 1 such points has length at least (j+1)M/4.

  Summing gives b ≥ (N_M−1)M + (N_q−N_M+1)⁺M/4, and this is attained. The sentence is an incremental reading of that bound, which is adequate for a remark.
- **"for t ≥ 2 … span (t−1)M+(49t+1)M/4": CORRECT.** The sample has N_M = t and N_q = 50t, so N_q − N_M + 1 = 49t + 1, and the span equals M(53t−3)/4. The condition t ≥ 2 is necessary: at t = 1 the true span is 51M/4, not 50M/4. The 49t zeros are free by Definition 2.1.
- **"E(μ) = 53M/400": CORRECT.** M(53t−3)/(400t) tends to 53M/400, and the limit exists by Lemma 3.1.
- **"b_10 = M/2 + 4·M/4 = 3M/2": CORRECT.** The six positive points have five gaps. The gap next to the point of mark M is at least M/2 and the other four are at least M/4 each, and spacing the points this way attains the bound. My exhaustive search over all orders and an independent integer-grid search also give 3M/2, and 3M/2 − 10·53M/400 = 7M/40.
- **Statements and labels:** lines 1–86 of rate.tex (Theorem 5.1, Corollary 5.2, Lemmas 5.3 and 5.4) are still identical to `main`, and the file still has the same nine labels. The other changed sentences (Φ_l ≤ k−1, T = ⌈n/r⌉, r < 2√n, ρ < (L+2)/2, δ_M) are unchanged from the last version and remain CORRECT.

## check.py
`python -I -S -B independent_check/p2_rate/check.py` exits 0, with all PASS lines.

R5 now checks:
- the closed form against the search over all orders for 109 small lists, with a control that fails as intended;
- b_10 = 3M/2 by search;
- the counts (49t, 50t, t) and the span M(53t−3)/4 for 2 ≤ t < 50;
- the t = 1 case;
- (b_n+M)/n ≥ 53M/400 for 2 ≤ n ≤ 2000;
- b_10 − 10E = 7M/40.

The docstring and PASS lines no longer claim more than the code checks. The spans for large n come from the hand-proved closed form, and the docstring now says so.

## Verdict
ACCEPT.
