# Mathematical comparison

## Final delivery, December 2026

One theorem is new. Nothing else in the mathematics changes: the statements and proofs of Sections 2–4, Propositions 6.1 and 7.1 and the whole supplement body are the reviewed ones. [Executable comparison](../../tests/test_journal_p2_sidma.py) · [Task evidence](../../ops/TASK-20261201__final_delivery/EVIDENCE.md)

### New Section 5: an explicit rate for quantile templates

| Statement | Content | Class |
| --- | --- | --- |
| Theorem 5.1 (`thm:rate`) | For nondecreasing $Q:(0,1]\to[0,M]$ and $n\ge2$: $-M\le b_n^Q-nE\le\frac52M\sqrt{n\log_2n}$, with the two-parameter bound (5.2) | exact theorem for $n\ge2^{11}$ and $n\le33$; computer-certified finite result for $34\le n<2^{11}$ |
| Corollary 5.2 (`cor:rate-ring`) | Ring radius; $R_p^*(n)=C_pn^{p+1}+O(n^{p+1/2}\sqrt{\log n})$ with explicit constants; arbitrary lists through the matched distance $W_n$ | proved corollary; inherits the computer-checked range |
| Lemma 5.3 (`lem:rate-types`), Lemma 5.4 (`lem:rate-rounding`) | Type lists; dyadic rounding with at most $|d|/r+(k-1)\rho$ blocks | exact |
| Remark 5.5 | Lower bound attained; the difference can be positive; boundedness and sharpness open | — |

The [independent review](../../ops/TASK-20261201__final_delivery/reviews/REVIEW_RATE.md) accepted the theorem and its corollaries and required four changes to the draft section, all applied: the finite computation is bounded ($0\le\kappa\le\rho\le13$, $34\le n<2^{11}$, trivial bound for $n\le33$) and names its script; the section follows `sections/words`, where $R_p^*$ and $C_p$ are defined; “by at most” replaces “by less than” (case $M=0$); two sentences of the article that the theorem makes false or stale are reworded. Recommended changes applied: the monotonicity sentence for $L\ge11$, the completed proof of Lemma 5.3, renamed blocks and lists, and the remark that the example template is not a quantile function.

The finite range is checked by [`independent_check/p2_rate/check.py`](../../independent_check/p2_rate/check.py) (standard library, integers only), written for the review without reading the generator in `research/fable_sprint_2026-11/rate/`. The regression test pins the statement, the ranges named in the proof and the imported labels, and replays the checker's arithmetic.

Sections 5 and 6 of the earlier numbering are now Sections 6 and 7; Propositions 5.1 and 6.1 are now 6.1 and 7.1. All cross-references are automatic, including those of the supplement.

### Sentences changed because of the theorem

| Location | Before | After |
| --- | --- | --- |
| Abstract | — | one sentence on the rate; “every fixed positive power of the labels” gains “with error term $O(n^{p+1/2}\sqrt{\log n})$” |
| §8.1, three sources of error | “Even for the quantile grid, the passage … uses the limit in Lemma 3.1.” | “For the quantile grid itself, Theorem 5.1 bounds the passage … by $\frac52M\sqrt{\log_2n/n}$.” |
| §8, open questions | “subleading terms remain open” | “the true order of the subleading term remain[s] open” |
| Data and code availability | — | repository URL and tag in print; pointer to the rate check; the supplementary ZIP named before the archive |

### Changes outside the mathematics

- **Bibliography** ([check](../../ops/TASK-20261201__final_delivery/reviews/P2_BIBCHECK.md)): `supnick` gains pages; `walters` gives series and volume instead of a DOI whose publisher page returns 404; self-archived sources print their URLs; the supplement entry for arXiv:2609.13630 carries the title of the arXiv record; issue numbers, editors and series added. Remark 6.2 quotes an Arb enclosure and now cites Arb.
- **Editor-facing wording** ([report](../../ops/TASK-20261201__final_delivery/reviews/EDITOR_P2.md)): title footnote says what the earlier version covered and carries the funding line; “the preprint version of this article” replaces “the earlier uniform-profile paper”; “Paper I” is introduced where first used; the proof outline of Proposition 7.1 says “the supplement” instead of “S1”; keywords and two added MSC codes; the acknowledgment names the AI tools (author to approve).
- **Positioning**: the introduction states the rate theorem and compares its order with the rate of Rhee and Talagrand for bin packing with random item sizes; “Related problems” names that analogue, the configuration linear program of Gilmore and Gomory, and the test problem of packing unequal disks; the stability bound of Section 3 is named as a Kantorovich (Wasserstein) distance; the subadditive lemma is attributed to Fekete. Eight references are added. Every clause about a cited work was checked against the source; two proposed references were left out because the clause about them could not be confirmed in the primary texts, and two clauses were reworded ([check](../../ops/TASK-20261201__final_delivery/reviews/P2_NEWREFS.md)).
- **Supplement**: the project name leaves the abstract and the first sentence; one disclaimer sentence of the abstract becomes “The bound first appeared as Proposition 7 of the preprint arXiv:2609.13630.” The regression applies these three replacements to the frozen S1 text. No formula, statement or proof step of the supplement changes.
- **Index of supplementary materials**: one justification sentence per item, as the journal asks.

The sections below record earlier states of the article. Their statement numbers, counts and digests describe those states.

## SIDMA major revision

The comparison below records the original format port. Its statement numbers, counts and hashes describe that historical article. The [referee baseline](https://github.com/falker47/ringmin/tree/b70e280203b8261814de2eb669ed752b2b31a86c/paper_assets/journal_p2_sidma) includes the subsequent proceedings-citation correction. The revised article reorders the proofs. Its [task evidence](../../ops/TASK-20261121__p2_sidma_major_revision/EVIDENCE.md) maps the revised results and verification to the referee's numbering. The supplement retains its standalone proof.

## November 2026 proof check

The proof check of lemmas L1–L8 found no error and no gap in S1. [Report](../../docs/referee/proofcheck-2026-11.md). One sentence in the proof of Lemma SM5.1 was reworded: “No grid point is at distance less than $1/(2n)$ from $B$” replaces “No grid point is within $1/(2n)$ of $B$”, because the two nearest grid points lie at distance exactly $1/(2n)$. The statement of the lemma, every formula and the order of the formulas are unchanged. The frozen S1 source, the companion ZIP and the standalone Proposition 7 supplement keep the original sentence; the [comparison test](../../tests/test_journal_p2_sidma.py) applies this one replacement to the frozen text.

## Historical SIAM format port

The SIDMA port preserves the reviewed mathematical text of the article and S1. The regression test compares the entire scientific body of each document, including the proofs, quantifiers, prose constants, tables, figure captions and data-availability instructions. It also compares both abstracts and every notation definition. It reads the source documents directly and pins their SHA-256 digests after LF normalization. [Comparison test](../../tests/test_journal_p2_sidma.py)

| Reviewed source | SHA-256 |
|---|---|
| Paper II, PR #11, `7dcad4f6c40ff0e48eb53cb7a8c6f5622d361509` | `18f810d43aecb651c9c529583d9aabba796d093cac0e73be050dfef587d42c40` |
| PR #4 source bundle, `lower_supplement/supplement.tex` | `ce376ae3521b172379c2a37f7a0905f8eff8b9591d44f423192c54acd56616b4` |

## Scope of the comparison

The only change inside a mathematical expression is an optional line break after the comma in the reflected-block cost interval. The article abstract spells out its three decimal macros and the symbol for the limiting coefficient. Their expansions match the reviewed definitions exactly. All other formula tokens, labels and their order match, including formulas without numbers.

The source comparison permits the two SIAM paragraph headings, one supplemental theorem link, the author’s LaTeX comment, the page break before the article references, and S1’s typesetting of one filename and link to the companion ZIP. The class supplies the running heads, numbering, bibliographic layout and supplementary title. The earlier arXiv Proposition 7 remains identified as such. Its counterpart here is Proposition 7.1, linked in both directions to Theorem SM1.1.

The ordered SHA-256 digests below use complete formula strings separated by a newline. Counts treat each inline dollar pair and each outer display as one expression. A multiline alignment counts as one display and may own several equation labels. Section totals include formulas in captions and tables. Hashes in the statement tables are the first 16 hexadecimal digits of the SHA-256 of the full environment.

## Article

| Section | Inline | Displays | Equation labels |
|---|---:|---:|---|
| Abstract | 13 | 0 | — |
| The minimum central circle | 27 | 0 | — |
| Exact Angular Comparison | 39 | 5 | `eq:theta`, `eq:line`, `eq:recurrence`, `eq:squeeze` |
| Existence by Genuine-Label Concatenation | 26 | 2 | `eq:limit`, `eq:copies` |
| A finite linear-programming characterization | 53 | 5 | `eq:types`, `eq:lp`, `eq:effective` |
| Prescribed radius profiles | 115 | 8 | `eq:profile-squeeze`, `eq:profile-change` |
| A certified upper bound | 22 | 2 | — |
| An Explicit Global Lower Endpoint | 34 | 4 | — |
| Finite values and open questions | 6 | 0 | — |
| Data and code availability | 1 | 0 | — |
| Acknowledgment | 0 | 0 | — |

The 336 inline formulas and 26 displays have 11 equation labels. The complete ordered formula digest is `5df909405130525e0f1bb70d8cc5e9c7a89f6881e702e3f7abac0b49c16daeaa`.

| SIAM statement | Source label | SHA-256 prefix |
|---|---|---|
| Definition 2.1 | `def:line` | `4efe2b38b6398fb4` |
| Lemma 2.2 | `lem:closing` | `c4b9b2378b10a056` |
| Lemma 2.3 | `lem:squeeze` | `6acd3c9e5e01ea67` |
| Theorem 3.1 | `thm:existence` | `fefec4b3f6ac8708` |
| Theorem 4.1 | `thm:lp` | `23e201ab4d5be92c` |
| Lemma 5.1 | `lem:profile-squeeze` | `f61ffbf871636523` |
| Lemma 5.2 | `lem:profile-copy` | `0179f47ecab25bf2` |
| Theorem 5.3 | `thm:profile-law` | `e07d717097f7a049` |
| Theorem 5.4 | `thm:profile-words` | `b93470b6637d53bc` |
| Corollary 5.5 | `cor:profile-adjacent` | `5524b387d8cde5d0` |
| Corollary 5.6 | `cor:profile-powers` | `5ad983556f21906f` |
| Proposition 6.1 | `prop:cert-upper` | `c018867fa6f5fb4d` |
| Remark 6.2 | Unlabelled reflected-block remark | `34db57f60578a0d7` |
| Proposition 7.1 | `prop:lower` | `51bd14ed243f5c7f` |

All 14 formal statements and all 12 proof environments are present in order.

## S1

| Section | Inline | Displays | Equation labels |
|---|---:|---:|---|
| Abstract | 1 | 1 | — |
| Statement, notation and proof dependencies | 17 | 3 | `eq:parameters`, `eq:Di`, `eq:objective`, `eq:mainbound` |
| Angular geometry and deletion (L1) | 24 | 3 | `eq:kernel`, `eq:sandwich` |
| Exact terminal parameters (L2) | 25 | 3 | `eq:J` |
| One outer order, its dual and its energy (L3) | 36 | 8 | `eq:gridgate`, `eq:dual`, `eq:E`, `eq:measure`, `eq:marginals` |
| Signed deletion, seams and finite errors (L4) | 99 | 12 | `eq:cutgate`, `eq:43`, `eq:54`, `eq:floorerrors` |
| One shared crossing budget (L5) | 21 | 2 | `eq:shared` |
| Finite minimax and transfer to the global problem (L6) | 31 | 6 | `eq:finitegates`, `eq:globalfinite`, `eq:finite` |
| The unique global width optimum (L7) | 33 | 6 | `eq:G`, `eq:Gprime`, `eq:zbracket`, `eq:cubiccertificate` |
| Reproducible rational arithmetic (L2 and L7) | 46 | 12 | — |
| The ordered passage to the limit (L8) | 26 | 5 | `eq:fixedlimit`, `eq:liminf` |
| Existence of the global limit | 53 | 5 | `eq:line`, `eq:bB`, `eq:globalsqueeze` |
| Verification scope and provenance | 1 | 0 | — |

The 413 inline formulas and 66 displays have 29 equation labels. The complete ordered formula digest is `254a450ad05a863106c86c63f305c8e5fdce973d610ecf97ed1441ba69ff64b7`.

| SIAM statement | Source label | SHA-256 prefix |
|---|---|---|
| Theorem SM1.1 | `thm:main` | `81b7211e3a92c3a4` |
| Lemma SM2.1 | `lem:sandwich` | `16752860ecafaa3f` |
| Lemma SM2.2 | `lem:deletiongeometry` | `a57a7fe8ca590869` |
| Lemma SM3.1 | `lem:terminal` | `5ecd71e2f57c59d7` |
| Lemma SM4.1 | `lem:dual` | `31f7cd37ca081dcf` |
| Lemma SM5.1 | `lem:strip` | `c7df31e0882f441a` |
| Lemma SM5.2 | `lem:variation` | `3077bfe036617002` |
| Lemma SM5.3 | `lem:54` | `70c30140f9c5a977` |
| Lemma SM5.4 | `lem:floors` | `520b38551edd4153` |
| Lemma SM6.1 | `lem:crossing` | `308d3c2fe366a637` |
| Proposition SM7.1 | `prop:finite` | `8d168dc22ef093d1` |
| Lemma SM8.1 | `lem:KKT` | `575856051a570b4c` |
| Lemma SM11.1 | `lem:existence` | `91149114c9fa6eec` |

All 13 formal statements and all 12 proof environments are present in order.

## Constants, figures and auxiliary evidence

The reviewed decimal definitions are `0.1405694688`, `0.140958576058` and `0.088581212993`. Both copies of `numbers.tex` have SHA-256 `41ac4263b42657c41427114c80ebec4f7fb1c180363cd349ea7ca6d6fc9c8cea`. The full-text comparison also covers constants outside math mode, the rational endpoints in S1, the finite-error coefficients, the width constraints and every entry of the certificate array and L1–L8 dependency table.

| Figure | PDF shared by both versions | SHA-256 |
|---|---|---|
| `fig:line` | `line_geometry.pdf` | `8486eed978e53d766fe4314616dd6081086f657859c44ddd39348fd796131726` |
| `fig:finite` | `finite_brackets.pdf` | `da886372abc670f60c6a66fce49b1b5db1e811956649c6e8b912730987c5b40b` |

S1 has no external figures. The 13 entries in its companion ZIP are byte-identical to the corresponding frozen package entries. SIAM BibTeX retains all 12 article references and 5 S1 references, including the original 12 DOI values in the article.

The format-port test at the linked referee baseline reproduces the historical comparisons. The current test protects the retained source, figures, certificate inputs and bibliography through the revision. The analytic results and finite certificate claims retain their classifications from the reviewed sources.

## Revision 2 of the release tag, December 2026

After the [final check](../../ops/TASK-20261201__final_delivery/reviews/FINAL_CHECK.md)
the repository links and the printed tag name of the article became
`paper-ii-sidma-r2`; journal names in the bibliography are abbreviated as
in Mathematical Reviews, as the journal asks; and the index of
supplementary materials says that `s1_support.zip` is kept byte for byte
from the earlier version. No sentence of the article or of the supplement
changes.

## Revision 3 of the release tag, 2 December 2026

SIAM's [policy on artificial intelligence](https://epubs.siam.org/artificial-intelligence)
(version 2.0, May 2026) asks that the report of AI use carry the statement
“The authors assume responsibility for all content.” The last sentence of
the Acknowledgment was “Responsibility for the mathematical statements and
presentation rests with the author”; it is now “The author assumes
responsibility for all content.” The repository links and the printed tag
name of the article became `paper-ii-sidma-r3`. Nothing else in the article
changes, and the supplement PDF is byte for byte the same.

The public arXiv:2609.13630v4 was built at `paper-ii-sidma-r2` and keeps
the earlier sentence and tag name. The index of supplementary materials now
points to the README of `s1_support.zip` for the verification command,
because the journal's submission site refuses a file that quotes it.

## Revision 4 of the release tag, 5 December 2026

Section 5 writes out steps that the proofs left implicit and adds one
example. The statements of Theorem 5.1, Corollary 5.2 and Lemmas 5.3 and
5.4, their numbers and every label are those of revision 3; the
[comparison test](../../tests/test_journal_p2_sidma.py) pins them by digest.

| Place | Change |
| --- | --- |
| Proof of Lemma 5.4 | Every block of $\mathcal F_l$ has $r2^{-l}$ points, so the coordinate sum of $\sum_Jh_Jc(J)$ is $r2^{-l}\sum_Jh_J$; this is what the next sentences use. |
| Proof of Lemma 5.4 | “it is smaller than the size of the support, hence at most $k-1$” becomes “If the support is nonempty, $\Phi_l$ is smaller than its size; in every case $\Phi_l\le k-1$”: the support can be empty. At the last level, independence leaves *at most* one support block per type. |
| Proof of Lemma 5.4 | The halved weights are named $g^{(l+1)}$. “add the costs over the levels” is written out with $C_l=\sum_Jg^{(l)}_J\operatorname{ext}(J)$ and $C_{\rho+1}=0$: reduction does not increase the cost and $C_{l+1}\le\sum_Jf_J\operatorname{ext}(J)$, so the blocks selected at level $l$ cost at most $C_l-C_{l+1}$ and their count vectors sum to $d^{(l)}-d^{(l+1)}$, with $d^{(\rho+1)}=0$. |
| Proof of Theorem 5.1 | $T=\lceil n/r\rceil$ because $r/k$ is an integer, which gives $n\le Tr\le n+r-1$ directly. |
| Proof of Theorem 5.1 | $r<2\sqrt n$ and $\rho<(L+2)/2$ are stated where $r+n/r\le\frac52\sqrt n$ and $n/k+k\rho\le\frac32\sqrt{n(L+2)}$ use them. |
| Remark 5.5 | The lower bound is attained for $\delta_M$, that is, for $Q\equiv M$ (other single atoms do not attain it). A law can also have a positive difference: for $\mu=\frac{49}{100}\delta_0+\frac12\delta_{M/4}+\frac1{100}\delta_M$ the sample of size $100t$, $t\ge2$, has span $(t-1)M+(49t+1)M/4$, so $E(\mu)=53M/400$, and $b_{10}^{Q_\mu}=M/2+4\cdot M/4=3M/2$, so $b_{10}^{Q_\mu}-10E(\mu)=7M/40$. The remark gives the cost argument in one sentence. |
| Data and code availability | The tag name and the repository links become `paper-ii-sidma-r4`. |

Classification: the new sentences of the proofs are steps of the exact
proof; the example is an exact result, with a hand proof of the least span
of lists of marks in $\{0,M/4,M\}$ and an exact check, R5 of
[`independent_check/p2_rate/check.py`](../../independent_check/p2_rate/check.py),
which also asserts $T=\lceil n/r\rceil$ in R1. An
[independent review](../../ops/TASK-20261205__paper_ii_r4_arxiv_v5/reviews/REVIEW_R4.md)
of the diff found every sentence correct and asked for the names
$g^{(l+1)}$, the bound $C_{l+1}\le\sum_Jf_J\operatorname{ext}(J)$ and the
spans of the example to be stated; they are. The supplement PDF is byte
for byte the same.

arXiv:2609.13630v5 is built from this revision, so the version on arXiv
and the manuscript for the journal carry the same article; v4 stays as
built at `paper-ii-sidma-r2`. Evidence:
[task dossier](../../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md).
