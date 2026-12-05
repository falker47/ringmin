# Paper II: what v5 changes with respect to v4

Public record: [arXiv:2609.13630](https://arxiv.org/abs/2609.13630), v4 of
1 December 2026, built at tag `paper-ii-sidma-r2`. Version 5 is built at
tag `paper-ii-sidma-r4`.

| Place | v4 | v5 |
|---|---|---|
| Proof of Lemma 5.4 | the coordinate sum of the weighted count vectors, the case of an empty support and the bookkeeping of costs over the levels are left to the reader | written out: every block of $\mathcal F_l$ has $r2^{-l}$ points; $\Phi_l\le k-1$ in every case; the halved weights are named $g^{(l+1)}$; at most one support block per type at the last level; with $C_{l+1}\le\sum_Jf_J\operatorname{ext}(J)$, the blocks selected at level $l$ cost at most $C_l-C_{l+1}$ and count $d^{(l)}-d^{(l+1)}$ |
| Proof of Theorem 5.1 | $n\le Tr\le n+r-1$ from the minimality of $T$; $1\le k<\sqrt n\le r$ | $T=\lceil n/r\rceil$ because $r/k$ is an integer; $r<2\sqrt n$ and $\rho<(L+2)/2$, which the next bounds use |
| Remark 5.5 | the lower bound is attained by a single atom; the example with a positive difference is a template, not the quantile function of a law | the lower bound is attained for $\delta_M$; new example of a law, $\mu=\frac{49}{100}\delta_0+\frac12\delta_{M/4}+\frac1{100}\delta_M$, with $E(\mu)=53M/400$ and $b_{10}^{Q_\mu}-10E(\mu)=7M/40$ |
| Acknowledgment, last sentence | “Responsibility for the mathematical statements and presentation rests with the author.” | “The author assumes responsibility for all content.” |
| Data and code availability | tag `paper-ii-sidma-r2` | tag `paper-ii-sidma-r4` |

Nothing else changes: title, abstract, statements, numbering, figures,
tables and the supplement are those of v4. No claim of v4 is withdrawn.

The manuscript is the one prepared for SIAM J. Discrete Math., without
line numbers. Its text equals the SIDMA PDF apart from the line numbers and
the review banner.

Verification behind this version:
[evidence](../../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md).
