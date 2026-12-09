# Paper I: what v5 changes with respect to v4

Public record: [arXiv:2607.28654](https://arxiv.org/abs/2607.28654), v4 of
11 November 2026, “Minimum central circles: chain order, seam
obstructions, and exact finite certification”.

| | v4 | v5 |
|---|---|---|
| Title | Minimum central circles: chain order, seam obstructions, and exact finite certification | Exact global bounds for minimum central circles with prescribed integer radii |
| Certified brackets | radii $1,\ldots,n$, $3\le n\le14$, width $10^{-11}$ | the same twelve brackets, reproduced by a second implementation, and twelve brackets for radii $1^2,\ldots,n^2$ |
| Certification method | radii $1,\ldots,n$ | any finite list of at least three distinct positive integer radii (Section 6, Appendix C) |
| Chain order | Supnick's tour for radii $1,\ldots,n$ | stated for arbitrary distinct positive radii (Theorem 3.2, with $N\ge3$); the tour theorem is proved in Appendix D under the four-point condition on distinct indices |
| Seam criterion | $k=1,2,3$ | $k=1,2,3$, unchanged; Remark 5.3 records, without proof, the law for every $k$, the interval certificate for $k\le5000$ and the notes that hold its proof |
| Companion constants | as in Paper II v3 | as in Paper II v5, including the bounds for square radii |
| Related work | discrete geometry | adds the global-optimization literature on circle packing and exact certificates |
| Computation | not described | Section 6.6: how the endpoints and witness orders were found, run times, and why the tables stop at $n=14$ |
| Class | article | Springer `sn-jnl` |

Nothing that v4 claims is withdrawn. The twelve linear brackets, the chain
theorem and the seam theorem are the same statements.

The manuscript is the one prepared for the Journal of Global Optimization.
Its text equals the JOGO PDF.

Reference [28] cites arXiv:2609.13630v5, the version on the arXiv page on
2026-12-09. Remark 5.3 and Section 10 send the reader to the tag
`paper-i-jogo-r3`, which exists on the remote since 2026-12-09 (commit
`55d16bf`).

Verification behind this version: [evidence of the final delivery](../../ops/TASK-20261201__final_delivery/EVIDENCE.md),
[evidence of revision 3](../../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md).
