# Cover letter: DRAFT, author to complete and sign

Parma, [date]

Professor Maya Stein
Editor-in-Chief, SIAM Journal on Discrete Mathematics

Dear Professor Stein,

I submit the manuscript “The minimum central circle for prescribed radius
profiles” for publication in SIDMA as a research article.

The problem is an ordering problem for disks. Given n disks, place them
around a central circle, each tangent to it, with disjoint interiors, and
minimize the central radius. The radii are N_n a_{n,i} with marks a_{n,i}
in a fixed interval [0, M]. The main results are the following.

1. A limit law (Theorem 3.2). If the empirical distributions of the marks
   converge weakly to mu, then R_n/(N_n n) tends to E(mu)/pi, where E(mu)
   is the limiting mean span of points on a line whose pairwise separations
   are at least the geometric means of their marks. The limit depends only
   on mu.
2. A linear program on words (Theorem 4.1). With k quantile types and words
   of length r, a finite linear program encloses E(mu)/pi in an interval of
   width M(1/k + 1/r)/pi. The upper side rests on a combinatorial recovery
   step: a rational optimal vertex is assembled into a batch with exactly
   the prescribed counts.
3. An explicit rate (Theorem 5.1). For the quantile sample of any law, the
   minimum span of n points differs from n E(mu) by at least -M and at most
   (5/2) M sqrt(n log_2 n). For radii i^p this gives
   R_p^*(n) = C_p n^{p+1} + O(n^{p+1/2} sqrt(log n)).
4. Certified constants. For radii 1, ..., n:
   0.1405694688 < C_* < 0.140958576058. For radii 1^2, ..., n^2:
   (434 + 4 sqrt 2)/(1587 pi) <= C_2 < 0.088581212993. The upper bounds are
   finite rational placements checked pair by pair in integer arithmetic.
   The lower bounds are proved in the supplement.

I believe the paper fits SIDMA under combinatorial optimization and
discrete geometry. The objects are orders and words, the tools are a linear
program with an integral recovery argument and a rounding lemma, and the
geometry enters through one comparison lemma.

Earlier version. The case of consecutive integer radii appeared in my
preprint arXiv:2609.13630 (version 3), which I upload with this submission.
Relative to it, the present manuscript (i) proves the limit and the
finite-word bounds for every bounded limiting distribution instead of the
uniform one, (ii) adds the explicit rate, (iii) replaces the earlier
four-block upper bound for C_* by a certified finite placement, which
improves it, and (iv) adds the results for square radii. The lower bound
for C_* is the one of the preprint, and its complete proof is in the
supplement. A first-page footnote records this. Version 5 of the preprint
is the present manuscript; version 4 differs from it in a few proof steps
of Section 5, one example and the Acknowledgment.

Companion paper. arXiv:2607.28654 treats finite n: chain order and
certified optima for 3 <= n <= 14. It is an unpublished preprint. I upload
it as a reference.

The manuscript has not been published and is not under consideration
elsewhere.

Supplementary materials: a 15-page PDF with the proofs of the two lower
bounds, and a ZIP archive with the exact-arithmetic scripts and
certificate. An index is included.

AI tools were used as stated in the Acknowledgment. I take full
responsibility for every statement, proof, computation and reference.

I received no funding for this work and have no competing interests.

[Optional: If it helps the assignment, the paper is closest to the areas of
... (one or two Associate Editors; see SUGGESTED_REVIEWERS.md).]

Yours sincerely,

Maurizio Falconi
Independent researcher, Parma, Italy
[e-mail as on the manuscript]

---

Notes for the author, not part of the letter.

- “Version 5 of the preprint is the present manuscript” is true only once
  arXiv has announced the replacement in `../arxiv_p2_v5/`, which takes a
  working day or more after the upload. If you submit to SIDMA before
  <https://arxiv.org/abs/2609.13630v5> opens, delete that sentence.
- The sentence on the companion paper says “unpublished preprint”. If
  Paper I is under review at a journal when you send this letter, say so.
- Before you make the PDF, remove the heading “Cover letter: DRAFT…” and
  this block of notes.
- The letter says “I take full responsibility for every statement, proof,
  computation and reference.” Sign it only if that is so.
