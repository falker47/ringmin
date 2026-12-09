# Mathematical comparison with the integrated draft

The mathematical text, table contents, figure captions and plotted data agree with the integrated Paper I at commit `040d301e600acc12430f76333ec3243268dd3d3e`, apart from the wording changes listed under [Editorial and typesetting changes](#editorial-and-typesetting-changes). The comparison covers all nine scientific sections and all three appendices, including ordinary prose between displays. The sections [Final delivery, December 2026](#final-delivery-december-2026) and [Revision 3, December 2026](#revision-3-december-2026) list the later changes; where they differ from a statement below about the abstract, the declarations, the date, the bibliography or the number of appendices, the latest one is current. [Reviewed source](https://github.com/falker47/ringmin/tree/040d301e600acc12430f76333ec3243268dd3d3e/paper_assets/journal_p1_v5) · [Executable comparison](../../tests/test_journal_p1_jogo.py)

## Normalized source comparison

The regression expands the reviewed table and appendix inputs in their original positions. It discards float placement, panel wrappers, image sizing and the page break before §9, maps the six graphic filenames, and collapses whitespace. It retains the captions, labels, mathematical delimiters, signs, tolerances, indices, row entries and proof text. The reviewed string contains 54,787 characters. Applying the listed wording changes to it yields the JOGO string exactly, with 66,009 characters after [revision 3](#revision-3-december-2026); the last 4,473 of them are the new Appendix D. The UTF-8 SHA-256 digests are:

~~~text
reviewed  2d6c96dd7319ea76b820c9968746c4a3a60284c343761631fd6eb2829569cd7a
JOGO      9c035569050ce52cbfcbbc49d5289be5859fbedf94794c562404fb498f565f3a
~~~

| Material compared | Result |
| --- | --- |
| Formal statements and proofs | Three theorem environments, two lemmas, one corollary and five proof environments agree, apart from the hypothesis $N\ge3$ now stated in Theorem 3.2 and one sentence of its proof, both listed below. The restated seam theorem, Lemmas A.1 and A.2 and their proofs in Appendix A are included in the full-text comparison. The shared theorem counters and the mathematical macros agree separately. |
| Equations and inequalities | All 13 equation environments, one numbered align environment, two unnumbered align environments, 37 bracket-delimited displays agree, and so does the inline mathematics outside the four reworded passages listed below, which add inline formulas and two equation references. All 21 explicit Appendix A equation tags are retained. |
| Tables | All eight tables agree in order, labels, cell contents and source precision. Their captions agree apart from the square-radius wording in Table 5. This includes both 12-row finite-bracket tables and all three appendix tables. |
| Figures | All six original vector PDFs have identical bytes in the new directory. Their cross-reference labels and reading order agree. Their captions agree apart from the square-radius wording in Figure 5. Each illustration now occupies its own single-column float. |
| Material outside the scientific body | The abstract retains the complete results passage beginning with “For radii”. The numerical macros and the revised Paper II comment are identical to the base, apart from the added macro `\CtwoLower` for the cited lower bound on $C_2$. The declaration text, including the AI paragraph, agrees verbatim. All 16 cited keys retain their DOI bindings. |

## Figure files

The reviewed filenames are relative to the integrated draft's figures directory. The JOGO package places them beside the manuscript as requested by the journal.

| Reviewed file | JOGO file | SHA-256 of both files |
| --- | --- | --- |
| 01_kernel.pdf | Fig1.pdf | 56bd1bf168c41bb958bdc5f5eecc32c1cc11eb55439c06b9e940c076f7d884a4 |
| 02_necklace.pdf | Fig2.pdf | 2c62cde67ae94c0934a393c196c6126466ccb9637d3993b9ffa7ba85fac562c3 |
| 03_seam.pdf | Fig3.pdf | cf32ba005067f8298ecf99ee29f5ccc0026cc8d12f66309b72958f802e951e9a |
| 04_witness.pdf | Fig4.pdf | 9318ed70e5a46f150e29a770aa2683f7bc86c7366bc0d149bac9b0c8e701d15f |
| 05_ratios.pdf | Fig5.pdf | 10818bdee83bd9edc7f8f8f5929dad0bd609ce14120f37711d442de2db4e8c18 |
| 06_deficits.pdf | Fig6.pdf | 98299cd045545272a8627e2b14a0eef9f8649ed1fe202cb8adb1c9fc2c373035 |

## Editorial and typesetting changes

The Springer Nature class supplies the author block, keywords, MSCs, theorem styles, captions, and numerical bibliography in citation order. The manuscript date is printed on the title page. The abstract names the input domain explicitly and then gives the two computed families. Data and code availability displays the requested commit marker. The author reminder beside the AI declaration is a TeX comment. The bibliography supplies publisher locations for the two chapters and the book.

The radii $1^2,\ldots,n^2$ are called square radii, as in the revised Paper II. The regression applies these six replacements to the reviewed text. Each reviewed phrase occurs exactly once. Labels, file names and the TeX comment above Table 5 keep the word “quadratic”.

| Location | Reviewed | JOGO |
| --- | --- | --- |
| §1, method overview | For the quadratic family it gives | For square radii it gives |
| §1, companion results | For quadratic radii it proves | For square radii it proves |
| §9 heading | Quadratic radii | Square radii |
| §9, deletion example | At quadratic $n=14$ | For square radii and $n=14$ |
| Table 5 caption | Certified global brackets for quadratic radii. | Certified global brackets for square radii. |
| Figure 5 caption | Normalized linear and quadratic brackets. | Normalized brackets for linear and square radii. |

The companion summary in §1 also cites the lower bound $(434+4\sqrt2)/(1587\pi)\le C_2$ from the revised Paper II, whose abstract states it and whose supplement proves it. Figure 5 still draws only the upper bound on $C_2$, since the lower bound lies about 0.0004 below it. The sentence that introduces the figure therefore names the bounds on $C_*$ and the upper bound on $C_2$. The regression applies this seventh replacement after the six above.

Further wording changes follow the November 2026 proof check, whose [report](../../docs/referee/proofcheck-2026-11.md) found no error and no gap. The regression applies them after the seven replacements above. Each reviewed phrase occurs exactly once.

| Location | Reviewed | JOGO |
| --- | --- | --- |
| §5, outline of Appendix A | A fan decomposition bounds every triangle defect below by $\delta_R=\theta_R(n,k)+\theta_R(k,n-1)-\theta_R(n,n-1)$. | Every triangle defect is bounded below by $\delta_R=\theta_R(n,k)+\theta_R(k,n-1)-\theta_R(n,n-1)$, and a fan decomposition writes each path slack as a sum of such defects. |
| Theorem 3.2, hypothesis | $0<r_1<\cdots<r_N$, the order obtained by | $0<r_1<\cdots<r_N$ with $N\ge3$, the order obtained by |
| Theorem 3.2, proof | Now use (4). | For any prescribed radii, a feasible placement in order $\sigma$ has central radius at least $R_{\rm full}(\sigma)\ge R_{\rm chain}(\sigma)$, by the remark before (4). This gives the lower bound. |
| §3, application of Supnick's theorem | Apply it to the Monge matrix $-\theta_R$. | Apply it to the matrix $-\theta_R$ on the ranked radii, with diagonal entries given by the same formula (2). By (5), which holds for all positive arguments, this matrix is Monge, including the inequalities that involve its diagonal. |

These changes leave the evidence and epistemic status of every claim as recorded in the [integrated claim map](../journal_p1_v5/CLAIMS_DIFF.md).

Run the comparisons from the repository root.

~~~console
python -m pytest tests/test_journal_p1_jogo.py
~~~

## Final delivery, December 2026

No theorem, lemma, corollary, proof step, table body, figure file or number changed. The regression applies the 21 replacements of `DELIVERY` after the 11 of `EDITORIAL`; each reviewed phrase occurs exactly once. [Executable comparison](../../tests/test_journal_p1_jogo.py) · [Task evidence](../../ops/TASK-20261201__final_delivery/EVIDENCE.md)

| Group | Change | Basis |
| --- | --- | --- |
| New remark | Remark 5.3 states the seam onsets for every $k$: $s_1=8$, $s_k=4k+5$ for $2\le k\le5$, $s_k=4k+6$ for $k\ge6$. It says that the law is not used and not proved in the paper, and names the proof notes and the interval certificate in the repository. It follows Corollary 5.2, so no earlier statement is renumbered. §1 and Appendix A point to it. Theorem 5.1 keeps $k=1,2,3$. | [Independent review](../../ops/TASK-20261201__final_delivery/reviews/REVIEW_SEAM.md): finite certificate accepted for $k\le5000$; proof for all $k$ accepted. The reviewer required the proof for $k\ge4$ to ship with the paper before the law is stated as a theorem; it is therefore a remark. |
| Positioning | §1 names the problem class (nonconvex global optimization, reverse convex non-overlap conditions, $(n-1)!/2$ cyclic classes) and the related test problem with the same radii. A related-work paragraph places the method among heuristic, spatial branch-and-bound, interval and exact-certificate approaches. §6.3 names the dynamic program and the traversal as a branch-and-bound. Thirteen references are added. | [Editor-facing pass](../../ops/TASK-20261201__final_delivery/reviews/EDITOR_P1.md). Every clause about a cited work was checked against the source; three were reworded because the sources did not support them as first drafted ([check](../../ops/TASK-20261201__final_delivery/reviews/P1_NEWREFS.md)). |
| Citation order | Tables and figures are first cited in numerical order: two forward table citations in §1 became section references; Figures 1 and 2 are cited where they appear; the sentence on Figure 5 moved from §1 to §9; Figure 6 is cited in Appendix A. | Journal guideline. |
| Wording | "revised companion paper", "revised Paper II", "published endpoint pairs", "finite preprint", "historical reconstructed solutions" are replaced by neutral wording; "developed by Tucker" became "presented by Tucker"; an internal provenance comment at the head of Appendix A is removed. | Editor-facing pass; bibliography check. |

Outside the scientific body:

- **Abstract.** One sentence names the problem class and one clause names the branch-and-bound; the results passage beginning with “For radii” is otherwise the reviewed one.
- **Keywords and MSC.** `global optimization, circle packing, computer-assisted proof, branch and bound, exact rational arithmetic, Monge matrices`; 90C26, 90C57, 52C15, 52C26, 65G30, 68V05.
- **Date.** December 1, 2026.
- **Data and code availability.** The repository URL is printed; the general-radii files are located by path and by the release tag `paper-i-jogo-r2`, which replaces the placeholder of `\GeneralRadiiCommit`; the name of an earlier release tag is no longer printed (the DOI identifies the archive).
- **Declarations.** The journal's headings are used. The statement on artificial intelligence names OpenAI ChatGPT and Codex and Anthropic Claude and says how the results are validated. The author approves this wording before submission.
- **Bibliography.** Corrections from the [bibliography check](../../ops/TASK-20261201__final_delivery/reviews/P1_BIBCHECK.md): `alt`, `hales`, `klemz`, `supnick`, `szabo-bounds`, `tucker`. The companion is cited as arXiv:2609.13630v4 under its new title; that version must be public before this manuscript is submitted. 29 entries, all cited.
- **Statement numbers.** Unchanged, except that Remark 5.3 is new.

## Revision 2 of the release tag, December 2026

After the [final check](../../ops/TASK-20261201__final_delivery/reviews/FINAL_CHECK.md)
Remark 5.3 locates the proof notes and the interval certificate “at tag
`paper-i-jogo-r2`” instead of “the repository revision cited in
Section 10”. Section 10 names an older commit first, where the certificate
folder does not exist, so the earlier wording could send a reader to the
wrong revision. `\GeneralRadiiCommit` is `paper-i-jogo-r2`. Nothing else in
the manuscript changes; the JOGO digest of the normalized text is
recomputed by the regression test.

## Revision 3, December 2026

No theorem statement, hypothesis, table body or constant changed. One sentence in the proof of Lemma 3.1 is reworded. The regression applies the 37 replacements of `REVISION3` after the 11 of `EDITORIAL` and the 21 of `DELIVERY`; each replaced phrase occurs exactly once. The new Appendix D follows the last reviewed sentence and is pinned by the statement of Proposition D.1, word for word, and by the SHA-256 digest of its normalized text. [Executable comparison](../../tests/test_journal_p1_jogo.py) · [Task evidence](../../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md)

| Group | Change | Basis |
| --- | --- | --- |
| Tour theorem | §3 states the hypothesis of the ordering theorem as the four-point condition on distinct indices, $c_{ij}+c_{kl}\le c_{ik}+c_{jl}\le c_{il}+c_{jk}$ for $i<j<k<l$, and obtains both inequalities from (5). The diagonal of the matrix is no longer used. The new Appendix D proves that under this condition the rank cycle of §3 is a maximum tour, by counting tour edges across cuts (Proposition D.1, tags (D.1) to (D.3)). The proof of Theorem 3.2 cites Proposition D.1 where it cited Supnick's theorem. The sentence that called the tour theorem the only imported ordering theorem is removed. Lemma 3.1 has a label. The statement of Theorem 3.2 is unchanged. | The proof is the one in the [November 2026 report](../../docs/referee/proofcheck-2026-11.md), restated for the hypothesis without a diagonal and rechecked line by line. Checks `P1-S8` to `P1-S11` and controls `P1-X7`, `P1-X8` of [`independent_check/fable_proofcheck`](../../independent_check/fable_proofcheck/README.md) follow it step by step in exact and interval arithmetic. A second reading by an agent that had not written the appendix found no error; the ranges and the three clarifications it asked for are in the text ([evidence](../../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md)). |
| Remark 5.3 | The law is the same. The remark first says what a reader can rerun: for every $k\le5000$ an interval certificate proves $\Delta_{k,m-1}>0>\Delta_{k,m}$ at the stated $m$, and Theorem 5.1 then gives $s_k=m$. It then names the notes that prove the law for every $k$ and says that they are not part of the paper. The certificate is printed as `research/seam_onset_certificate`. | The four certificate files were moved unchanged from `research/fable_sprint_2026-11/seam/`. Both verifiers and the negative controls were rerun from the new path. |
| Lemma 3.1 | In the proof, “The analytic extension to the diagonal permits this integration.” becomes “Formula (6) holds on all of $(0,\infty)^2$, the diagonal $a=b$ included, so the rectangle may meet the diagonal.” The statement of the lemma is unchanged. | The kernel (2) is defined and smooth for all positive arguments, so nothing is extended; (6) is the same formula on the diagonal. Noted by the second reading of Section 3 and approved by the author. |
| Exposition | §1 gains three sentences: for a fixed cyclic order the feasible angles at a given radius form a system of difference constraints (§4), so the nonconvexity lies in the choice of the order; the bounds are theorems; and the lower endpoint at $n=14$ excludes all 3,113,510,400 classes of cyclic orders (Table 3). The new §6.6 says how the endpoints and the witness orders were found, gives recorded run times, and says why the tables stop at $n=14$. §6.5 has a label. | Texts approved by the author on 2026-12-09. The source of each fact is listed in the task evidence. |
| Appendix A | The restated theorem is a `theorem` environment that prints the number of Theorem 5.1. Lemmas A.1 and A.2 are `lemma` environments with `proof` environments. Sixteen hand-written cross-references (lemmas, parts of the theorem, subsections) are `\ref` commands to new labels. | The built PDF prints the same numbers as before: Theorem 5.1, Lemmas A.1 and A.2, Appendices A.2, A.4, A.5, A.6.1, A.6.2, parts 1 to 3. The 21 equation tags (A.1) to (A.21) are retained. |

The manuscript now has four theorem environments (one of them the restatement in Appendix A), four lemmas, one corollary, one proposition, one remark and eight proof environments. Equations (1) to (14), Tables 1 to 8 and Figures 1 to 6 keep their numbers. Proposition D.1 and §6.6 are new.

Outside the scientific body:

- **Abstract.** The opening names the problem class, the two-sided bound and the verifier in three sentences approved by the author. The results passage beginning with “For radii” is unchanged. 209 words.
- **Date.** December 9, 2026.
- **Data and code availability.** The general-radii files are located by the release tag `paper-i-jogo-r3`. One new sentence says that the tag, not the archived release, identifies them.
- **Bibliography.** The companion is cited as arXiv:2609.13630v5, the version on its arXiv page on 2026-12-09. 29 entries, all cited.
