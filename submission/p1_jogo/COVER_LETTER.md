# Cover letter: DRAFT, author to complete and sign

Parma, [date]

Professor Sergiy Butenko
Editor-in-Chief, Journal of Global Optimization

Dear Professor Butenko,

I submit the manuscript “Exact global bounds for minimum central circles
with prescribed integer radii” for publication in the Journal of Global
Optimization.

The paper certifies the global optimal value of a nonconvex unequal-circle
problem in exact arithmetic. Disks of prescribed distinct integer radii
must touch a central circle externally, with disjoint interiors, and the
central radius is minimized over all cyclic orders and placements. It makes
three contributions.

Exact certificates in place of tolerances. For radii 1, ..., n and
1^2, ..., n^2 with 3 <= n <= 14 (24 instances, up to 3.1·10^9 cyclic orders
each) the optimal value is enclosed in an interval of width 10^-11. Every
cyclic order is excluded at the lower endpoint by a branch-and-bound whose
bounds come from a dynamic program over subsets; the upper endpoint has a
rational feasible point. A standard-library verifier replays both parts in
integer and rational arithmetic in a few seconds.

A relaxation solved explicitly. The adjacent-pair relaxation is a traveling
salesman problem with an anti-Monge kernel, so Supnick's tour is optimal
for arbitrary distinct radii.

An exact test of tightness. For consecutive radii a single inequality
decides whether the relaxation bound is attained by its own order. For
radii 1, ..., n it is attained through n = 7 and fails from n = 8.

The work continues a line published in this journal: rigorous
computer-assisted proofs for packing problems (Markót 2021; Montanher et
al. 2019), reliable global optimization for circle covering (Cafieri and
Messine 2025) and global optimization of unequal-circle packing (Grosso et
al. 2010; Wang and Gounaris 2021; Fischer et al. 2026). It differs in using
a combinatorial relaxation and exact arithmetic in place of interval or
spatial branch-and-bound.

The manuscript has not been published and is not under consideration
elsewhere. A preprint is available as arXiv:2607.28654 (DOI
10.48550/arXiv.2607.28654), under the arXiv.org perpetual, non-exclusive
license 1.0. Its earlier versions carried the title “Minimum
central circles: chain order, seam obstructions, and exact finite
certification”. The paper cites a separate companion manuscript on the
asymptotic behaviour, arXiv:2609.13630 [status: preprint / under review at
...], under the same arXiv license. The two do not overlap in
results. Certificates and verifiers are public; Section 10 gives the
repository revision and the archive DOI.

I am the sole author. I received no funding and have no competing
interests. My use of AI tools is declared in the Statements and
Declarations.

Yours sincerely,

Maurizio Falconi
Parma, Italy
[e-mail as on the manuscript]

---

Notes for the author, not part of the letter.

- Send this only after the arXiv replacement in `../arxiv_p1_v5/` is
  public, so that the preprint and the submission carry the same title.
- If Paper II is under review at SIDMA when you send this letter, say so in
  the bracket on the companion manuscript.
- Before you paste or attach the letter, remove the heading “Cover letter:
  DRAFT…” and this block of notes.
- If you suggest reviewers, the guidelines want their identification in the
  submission letter: append the list from `SUGGESTED_REVIEWERS.md`.
