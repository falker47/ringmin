# Cover letter: DRAFT, author to complete and sign

Parma, [date]

Professor Sergiy Butenko
Editor-in-Chief, Journal of Global Optimization

Dear Professor Butenko,

I submit the manuscript “Exact global bounds for minimum central circles
with prescribed integer radii” for publication in the Journal of Global
Optimization.

The paper treats a nonconvex packing problem. Disks of prescribed distinct
integer radii must touch a central circle externally, with disjoint
interiors, and the central radius is to be minimized over all cyclic orders
and placements. For radii 1, ..., n and for radii 1^2, ..., n^2, with
3 <= n <= 14, it certifies the global optimal value within a bracket of
width 10^-11.

The method is a certified branch-and-bound over cyclic orders. At the lower
endpoint, outward-rounded angle enclosures and an integer dynamic program
on induced cycles exclude every order, and a rational buffer keeps each
exclusion strict above the endpoint. At the upper endpoint, rational
Cartesian coordinates give a feasible placement. A standalone verifier
replays both parts in integer and rational arithmetic, and a second
implementation reproduces the twelve brackets for radii 1, ..., n. Two
structural results accompany the computation. The angular kernel is
strictly anti-Monge, so Supnick's tour solves the adjacent-chain relaxation
for arbitrary distinct radii. For consecutive radii k, ..., n a single seam
deficit decides feasibility of that tour at the chain root, with first
failures at n = 8, 13, 17 for k = 1, 2, 3. For radii 1, ..., n the
canonical order is globally optimal through n = 7.

I believe the paper fits the journal. It gives computer-assisted global
optimality certificates for a packing problem, in the line of the
interval-based proofs for circle packing and covering that the journal has
published, and it does so with a combinatorial bound and exact arithmetic.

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
