# EDITOR_P1 — Journal of Global Optimization, desk triage and submission kit

Manuscript read in full (main text, three appendices, `numbers.tex`, `references.bib`, compiled `main.pdf`, 27 pages):
`<scratch>\wt\p1\paper_assets\journal_p1_jogo\main.tex`

All web facts below were fetched on **2026-12-01**. No repository file was edited, no account created, no form submitted, nobody contacted, no manuscript content sent anywhere. Saved copies of the fetched pages are in `<scratch>\editor\web\`.

## Verdict

**Desk-reject risk as the draft stands: HIGH. After the Part C edits: MEDIUM.**

The mathematics is not the problem at the desk. The draft loses the editor on page 1 and on page 13:

1. **Visible unfinished state.** The compiled PDF prints `revision [commit after merge]` (p. 13), a stale title-page date (`September 19, 2026`), the release tag `v1.1.0-dcg-presubmission` (names another journal), and reference [15] is a two-sentence narrative with a hidden GitHub link to `journal_p2_sidma/main.pdf`. The AI statement is incomplete by the author's own TeX comment.
2. **It does not read as global optimization.** The words "global optimization", "nonconvex" and "branch-and-bound" never occur. Sentence 4 of the paper attributes the problem to a Stack Exchange user by first name. Keywords and MSC are discrete-geometry codes (no 90C26).
3. **Related work is a list, not a position.** It cites Markót/Csendes/Montanher but never says how this method differs, omits the journal's own recent unequal-circle papers, and leaves the dynamic program unattributed (it is Held–Karp).

Everything in 1–3 is fixable without new mathematics (33 proposed edits, Part C). What is not fixable by wording — no running times, no solver comparison, n ≤ 14 — is recorded at the end of Part C.

---

## Part A — Official journal facts (all fetched 2026-12-01)

| Topic | Fact | URL |
|---|---|---|
| Scope | "…the journal's scope covers optimization in the widest sense, including nonlinear, mixed integer, **combinatorial**, stochastic, robust, multi-objective optimization, **computational geometry**, and equilibrium problems." Also: "short communications on both open and solved global optimization problems." | https://link.springer.com/journal/10898/aims-and-scope |
| Editor-in-Chief | **Sergiy Butenko**, Texas A&M University (listed alone under "Editors-in-Chief"). Managing Editor: Ana Maria A. C. Rocha (Minho). Advisory Editor: Panos M. Pardalos. | https://link.springer.com/journal/10898/editorial-board |
| Metrics | IF 1.8 (2025); 5-year IF 2.2; **median 19 days to first decision**; hybrid journal. | https://link.springer.com/journal/10898 |
| Review model | "peer reviewed (**single-anonymous**)". No anonymisation needed; repository links may identify the author. | https://link.springer.com/journal/10898/ethics-and-disclosures |
| Submission system | **Editorial Manager**, https://www.editorialmanager.com/jogo (the "Submit your manuscript" link on the journal home). Not Snapp. | https://link.springer.com/journal/10898 |
| Abstract | "150 to 250 words", no undefined abbreviations, no unspecified references. Draft: about 157 words (each inline formula counted as one word) — inside the limit, near the floor. | https://link.springer.com/journal/10898/submission-guidelines |
| Keywords | "4 to 6 keywords". | same |
| MSC | **Not mentioned** in the submission guidelines. Recent JOGO papers usually print MSC codes (3 of 5 sampled: Markót 2021, Montanher 2019, Fischer 2026), so keep them. | same; article pages below |
| Length | **No page or word limit stated.** | same |
| LaTeX | "Manuscripts should be submitted in LaTeX. We recommend using Springer Nature's LaTeX template." Upload source, all style files and figures, **plus a PDF of the compiled output**. "Please do not use subfolders." | same |
| Template version | Current package: "journal article template package (**December 2024 version**)". Editorial Manager "compiles files to PDF via **TexLive 2018**". `.bib` or `.bbl` plus the `.bst`, uploaded as "Manuscript" item types. | https://www.springernature.com/gp/authors/campaigns/latex-author-support |
| Reference style | Numbers in square brackets; examples are in the form `Hamburger, C.: Title. Ann. Mat. Pura Appl. 169, 321–354 (1995)` — this is what `sn-mathphys-num` produces. **No specific `.bst` is named; `sn-mathphys-num` conforms.** DOIs as full links. Journal names abbreviated per LTWA, or "if you are unsure, please use the full journal title". | submission-guidelines |
| Reference list content | "should only include works that are cited in the text and that have been published or accepted for publication." Springer's policy page separately allows preprints: "Preprints may be cited in the reference list", format `… Preprint at http://arxiv.org/abs/… (2002).` | submission-guidelines; https://link.springer.com/brands/springer/journal-policies (Preprint sharing) |
| Preprints | "Posting of preprints is not considered prior publication." "Authors should **disclose details of preprint posting, including DOI and licensing terms, upon submission**." | https://link.springer.com/brands/springer/journal-policies |
| Declarations | Heading "Statements and Declarations"; "submissions that do not include relevant declarations will be returned as incomplete." Placed before the reference list "under a heading of 'Funding' and/or 'Competing interests'. Other declarations include Ethics approval, Consent, Data, Material and/or Code availability and Authors' contribution statements." | submission-guidelines |
| Data policy | Springer Nature standard research data policy: a Data Availability Statement is **mandatory**; sharing is "strongly encouraged"; "Peer reviewers are entitled to request access to underlying data (and code)". The current pages no longer use "Type 1–4" labels. | submission-guidelines; https://www.springernature.com/gp/authors/research-data-policy |
| AI / LLM (journal page) | LLMs "do not currently satisfy our authorship criteria". "Use of an LLM should be properly documented in the Methods section (and if a Methods section is not available, in a suitable alternative part)". Copy-editing use need not be declared. | submission-guidelines |
| AI / LLM (publisher policy, current) | Risk framework. **Amber** (permitted with disclosure): AI that "contributes to reasoning", "drafting sections based on author input"; declaration must "provide clear methodological description and **validation steps** and take accountability". **Red** (not permitted): "Using an LLM to generate core research reasoning without disclosure", "Generating hypotheses, analyses or conclusions and presenting them as human-derived". Editors are told "The presence of an AI declaration does not indicate concern" but "may seek clarification where a declaration lacks sufficient detail". | https://link.springer.com/brands/springer/journal-policies (Artificial intelligence); https://www.springernature.com/gp/policies/editorial-policies/using-ai-in-research ; https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation ; https://www.springernature.com/gp/policies/editorial-policies/ai-editor-guidance |
| Figures | Vector preferred as EPS (PDF works with pdflatex); fonts embedded; files named `Fig1`, …; "Figures should always be cited in text in consecutive numerical order"; same rule for tables; no punctuation at the end of a caption. | submission-guidelines |
| Supplementary | Allowed, including `.zip`; cite as "Online Resource n", name files `ESM_n`; each file must carry title, journal, author, affiliation and e-mail. | same |
| Reviewers | "Authors are welcome to suggest suitable reviewers and/or request the exclusion of certain individuals." Each suggestion needs "an institutional email address … or … a link to a personal homepage, a link to the publication record or a researcher or author ID in the submission letter". Mix of countries and institutions. | same |
| Cover letter | Not listed as mandatory. The corresponding author must provide "transparency on re-use of material and mention any unpublished material … included in the manuscript in a cover letter to the Editor". | same (Role of the Corresponding Author) |
| Earlier rejections | **No rule requires disclosing rejections by other journals.** Required only: not published before, not under consideration elsewhere. | same (Manuscript Submission) |
| Unaffiliated author | "For authors that are (temporarily) unaffiliated we will only capture their city and country of residence, not their e-mail address unless specifically requested." ORCID "if available". | same (Title Page) |
| APC | Open access optional: £2190 / $3090 / €2490. Subscription route has no charge. | https://link.springer.com/journal/10898/how-to-publish-with-us |

**Editorial Manager steps as far as public pages describe them** (I did not register or log in; fields beyond these are not publicly documented on the pages fetched):
1. Register or log in as "Author" (https://www.editorialmanager.com/jogo/mainpage.html).
2. "Submit a Manuscript"; Article Type **"Manuscript"** (stated in the special-issue notice on the journal home page, which also names a **"Questionnaire page"**; for a regular paper select no special issue).
3. Upload files: `.tex`, `sn-jnl.cls`, `.bst`, `.bib` or `.bbl` (item type "Manuscript"), figures, and the compiled PDF; no subfolders.
4. Funding information "needs to be disclosed upon submission of the manuscript in the peer review system" (submission-guidelines, Competing Interests).
5. Suggest or exclude reviewers.
6. The system builds one PDF "to be APPROVED by you at the end of the submission process" (EM main page).

**Local template check.** `sn-jnl.cls` in the folder identifies itself only as `2019/11/18 v0.1` (as far as I recall every release carries this string — unverified). It accepts `sn-mathphys-num`, which only the newer packages have. I did not download the December 2024 zip (a download needs your go-ahead); compare the two `.cls`/`.bst` files with it before upload. `\pdfinfoomitdate`, `\pdftrailerid`, `\pdfsuppressptexinfo` exist in pdfTeX of TeX Live 2018, so they should compile on Editorial Manager. Font embedding of `Fig1..6.pdf` was not checked (`pdffonts` unavailable here).

**Who would handle it.** Names and affiliations are from the editorial-board page; the expertise notes rest on the cited papers (DOIs Crossref-checked today) unless marked.
- Tibor Csendes (Szeged) — co-author of refs [1], [2] of the draft; interval circle packing.
- Frédéric Messine (LAPLACE, Toulouse) — rigorous interval covering, JOGO 2025, 10.1007/s10898-025-01557-7.
- Chrysanthos E. Gounaris (Carnegie Mellon) — exact unequal-circle packing, JOGO 2021, 10.1007/s10898-020-00976-y.
- Marco Locatelli (**University of Parma**) and Fabio Schoen (Florence) — unequal disks in a circle, 10.1016/j.orl.2007.03.001 and 10.1007/s10898-009-9458-3. The author's address is Parma: no formal conflict for an unaffiliated author, but declare any personal or professional link.
- Leo Liberti (École Polytechnique) — symmetry breaking in spatial B&B for circle packing, 10.1016/j.dam.2012.07.020.
- Aida Khajavirad (Lehigh) — convexifications for circle packing, 10.1016/j.orl.2024.107197.
- Nikolaos Sahinidis (Georgia Tech) — 10.1007/s10898-025-01476-7.
- E. M. T. Hendrix, Ernesto G. Birgin — packing and B&B (from memory, not re-verified today).

**Closest recent JOGO papers** (DOIs checked on Crossref or the Springer page today; lengths from page ranges):

| Paper | DOI | Length | Why it matters |
|---|---|---|---|
| Markót, Improved interval methods for solving circle packing problems in the unit square, JOGO 81 (2021) 773–803 | 10.1007/s10898-021-01086-z | 31 pp | Computer-assisted optimality proofs; already cited. MSC 52C15, 52C26, 65G30, 65K05, 90C30. |
| Montanher, Neumaier, Markót, Domes, Schichl, Rigorous packing of unit squares into a circle, JOGO 73 (2019) 547–565 | 10.1007/s10898-018-0711-5 | 19 pp | Already cited. Keywords include "Computer-assisted proof"; MSC 52C15, 90C26, 65K05, 65G30. |
| Cafieri, Messine, Covering a rectangle with 6 circles: a reliable mathematical programming approach, JOGO 93 (2025) 733–745 | 10.1007/s10898-025-01557-7 | 13 pp | Abstract: "a rigorous global optimization-based approach to a problem arising in discrete geometry". Direct precedent for the framing. **Not cited.** |
| Fischer, Romanova, Stetsyuk, Tyvodar, Symmetry breaking constraints for packing unequal circles into a minimal outer circle, JOGO (online 12 Jan 2026) | 10.1007/s10898-025-01584-4 | 18 pp | Unequal circles, minimal circle, symmetry reduction; MSC 90C26, 52C15, 90C90. **Not cited.** |
| Wang, Gounaris, On tackling reverse convex constraints for non-overlapping of unequal circles, JOGO 80 (2021) 357–385 | 10.1007/s10898-020-00976-y | 29 pp | Exact B&B for unequal circles. **Not cited.** |
| Grosso, Jamali, Locatelli, Schoen, Solving the problem of packing equal and unequal circles in a circular container, JOGO 47 (2010) 63–81 | 10.1007/s10898-009-9458-3 | 19 pp | Heuristic global optimization, unequal circles. **Not cited.** |
| Kuznetsov, Sahinidis, New bounds and formulations for the deterministic global optimization of Lennard–Jones clusters, JOGO (online 11 Mar 2025) | 10.1007/s10898-025-01476-7 | 20 pp | Small-instance deterministic global optimality with symmetry elimination. |
| Fischer, Litvinchev, Romanova, Stetsyuk, Yaskov, Packing spheres with quasi-containment conditions, JOGO 90 (2024) 671–689 | 10.1007/s10898-024-01412-1 | 19 pp | Recent packing paper. |
| Kallrath, Ryu, Song, Lee, Kim, Near optimal minimal convex hulls of disks, JOGO 80 (2021) 551–594 | 10.1007/s10898-021-01002-5 | 44 pp | Disks with given radii, geometric objective. |
| Kampas, Pintér, Castillo, Packing ovals in optimized regular polygons, JOGO 77 (2020) 175–196 | 10.1007/s10898-019-00824-8 | 22 pp | Typical length. |

Typical length is 13–31 journal pages. The draft is 27 template pages (13 main, 2 references, 11 appendix): within range.

---

## Part B — Desk-reject risk by item

| Item | Risk | Reasons |
|---|---|---|
| **Scope fit** | **Medium–high** as written; low–medium after edits | The scope page names combinatorial optimization and computational geometry, and the journal published Markót, Montanher and Cafieri–Messine. But the draft never calls the problem a global optimization problem, never says "nonconvex" or "branch-and-bound", and opens with Supnick/Monge and a seam criterion. The method is in fact a combinatorial branch-and-bound over cyclic orders with an exact Held–Karp bound and exact-arithmetic certificates; it must be named as such. |
| **Title** | Low–medium | "Exact global bounds" is accurate and has "global". "Minimum central circles" is opaque to a reader who has not seen the problem. See Voice notes. |
| **Abstract** | Medium | Within 150–250 words. Opens well with the question. Then eight short sentences of certificate mechanics and no word on why this is an optimization result. No "global optimization", no "branch-and-bound". |
| **First page** | **High** | Sentence 4: "Dan posed the problem … on Mathematics Stack Exchange" — first name only, a hidden hyperlink, no reference entry. No statement of the problem class, no motivation for JOGO readers, no link to the unequal-circle benchmark with the same radii `r_i = i` (packomania lists "Circles in a circle (r_i = i)"; verified today at http://www.packomania.com). The contribution bullets are clear but written for geometers. |
| **Related work** | **Medium–high** | The verified-packing references are present ([1]–[4]) but the paragraph only lists them; the single differentiating sentence is geometric. Missing: the global-optimization circle-packing line (Castillo–Kampas–Pintér 2008; Hifi–M'Hallah 2009), unequal circles in a smallest circle (Addis–Locatelli–Schoen 2008; Grosso et al. 2010; Specht's packomania), exact approaches in JOGO itself (Wang–Gounaris 2021; Fischer et al. 2026; Cafieri–Messine 2025), attribution of the dynamic program (Held–Karp 1962, Bellman 1962), and the exact-arithmetic certificate tradition (Cook et al. 2013; Cheung–Gleixner–Steffy 2017). Stoyan–Yaskov and López–Beasley are optional; they are heuristics for strips and other containers and add little. Mis-positioned: Hales (Kepler) and Collins–Stephenson/Mathews–Zymaris/Klemz are geometry context and should follow, not precede, the optimization positioning. Opening the list with "Szabó and coauthors study bounds" gives the wrong first impression. |
| **Length and structure** | Low–medium | Length fine. No Conclusions section (near-universal in JOGO). Section 8 (floating circles) is uncertified numerics inside an "exact" paper and uses internal jargon ("paid", "free", "historical", "finite preprint"). Appendix A restates the kernel, Lemma 2.1 and the rank rule, with hand-typeset theorem and lemma headings and hard-coded "Appendix A.5" references: it reads as pasted from another document. |
| **Keywords and MSC** | Medium (trivial to fix) | Current keywords lack "global optimization"; "discrete geometry" and "computational geometry" signal another venue. Current MSC 52C26, 52C15, 05C85, 90C27 has no 90C26 and no verified-computing code; 05C85 (graph algorithms) is a weak fit. Proposal below. |
| **Professionalism** | **High** | (a) `[commit after merge]` printed in the PDF. (b) Title-page date "September 19, 2026", produced by a template hack. (c) "release v1.1.0-dcg-presubmission" names another journal. (d) Reference [15] is narrative text with a hidden GitHub link whose path contains `journal_p2_sidma`. (e) "revised companion paper", "revised Paper II", "public finite preprint", "historical reconstructed solutions", "published endpoint pairs": internal version talk; "published" invites a prior-publication query. (f) Repository and question URLs exist only as hidden hyperlinks, so they vanish in print. (g) Source comments `% author: add Claude (Anthropic) to this statement`, `% Transposed from accepted baseline 6c16af4`, `% requires the revised Paper II on arXiv before submission` travel with the source to the publisher. (h) Figures are cited in the order 5, 3, 6, 2, 4 and Fig. 1 is never cited; tables in the order 2, 5, 1, 4, 3. |
| **AI statement vs policy** | Medium–high | Declared uses ("mathematical exploration … manuscript drafting") fall in the Amber class, which is permitted **with** disclosure and "validation steps". The statement lists uses and accountability but (i) is incomplete — the author's own comment says Claude must be added, and undisclosed reasoning support is in the Red class; (ii) gives no validation steps; (iii) is merged into a block whose headings do not match the journal's. |
| **Significance** (not fixable by wording) | Medium–high | n ≤ 14; no running times, hardware or scaling; no comparison with a general-purpose global solver; half the headline results (square radii) are not in the DOI archive. A sceptical editor may see a carefully certified small enumeration. See "Recorded, not applied". |
| **Companion dependence** | Medium | Page 2 quotes constants that exist only in a version of Paper II not yet on arXiv (arXiv shows v3 of 11 Nov 2026 as current). Submission must wait for that version. |

**The all-k seam law (decided: a remark after the seam theorem).**
- **Abstract: no.** The abstract should state only what this paper proves. A result whose proof for k ≥ 4 sits in archived notes would be the one abstract claim a referee cannot check in the manuscript, and the guidelines forbid "unspecified references" there.
- **Introduction: a pointer clause only, without the formula.** It pre-empts "why only k = 1, 2, 3?" at no cost. Stating the law itself on page 1 would advertise an unrefereed proof before the editor has seen the certified results. Proposed clause: edit E30.
- Two consistency points for whoever writes the remark: cite the notes through the Zenodo DOI (the reference list may not hold unpublished notes, but a DOI-archived dataset or software record is allowed), and adjust the sentence "The proof does not assert … nor give an explicit formula for their onsets" in Appendix A (edit E29).

**MSC 2020 check** (zbMATH Open API, 2026-12-01):

| Code | Official title | Use |
|---|---|---|
| 90C26 | Nonconvex programming, global optimization | **Primary** |
| 90C57 | Polyhedral combinatorics, branch-and-bound, branch-and-cut | Yes |
| 52C15 | Packing and covering in 2 dimensions (aspects of discrete geometry) | Yes |
| 52C26 | Circle packings and discrete conformal geometry | Yes |
| 65G30 | Interval and finite arithmetic | Yes |
| 68V05 | Computer assisted proofs of proofs-by-exhaustion type | Yes |
| 90C27 | Combinatorial optimization | Alternative to 68V05 |
| 65G20 | Algorithms with automatic result verification | Alternative to 65G30 |
| 05B40 | Combinatorial aspects of packing and covering | Not needed |
| 05C85 | Graph algorithms (graph-theoretic aspects) | Drop |
| 90C39 | (lookup failed today; "Dynamic programming" from memory, unverified) | Not proposed |

**Proposed keywords (6):** Global optimization · Circle packing · Computer-assisted proof · Branch and bound · Exact rational arithmetic · Monge matrices

**Proposed MSC:** 90C26 · 90C57 · 52C15 · 52C26 · 65G30 · 68V05

---

## Part C — Concrete edits (no new mathematics)

Snippets are unique in the current file. Line numbers refer to the copy of 2026-12-01 12:16 and may drift. "↵" marks a line break inside the quoted source.

### C.1 Submission blockers

**E1.** `numbers.tex`, `\GeneralRadiiCommit` (line 6)
- OLD: `\newcommand{\GeneralRadiiCommit}{[commit after merge]}`
- NEW: `\newcommand{\GeneralRadiiCommit}{\texttt{<40-character SHA>}}` — the author supplies the SHA of the commit that contains `paper_assets/general_radii`.
- Why: the placeholder is printed in the PDF (p. 13).

**E2.** `numbers.tex`, line 1
- OLD: `% requires the revised Paper II on arXiv before submission`
- NEW: (delete the line)
- Why: `build.py` inlines `numbers.tex`, so this comment ships in the submitted source. Precondition: the constants below it must match the arXiv version that is live on the day of submission.

**E3.** `main.tex`, preamble, snippet `sn-jnl stores the manuscript date` (lines 23–28)
- OLD:
```latex
% sn-jnl stores the manuscript date but omits it from the title block.
\date{September 19, 2026}
\makeatletter
\let\originalprintabstract\printabstract
\renewcommand{\printabstract}{{\normalfont\small\@date\par}\originalprintabstract}
\makeatother
```
- NEW: (delete all six lines)
- Why: stale date on the title page; the template deliberately prints none; the journal records its own received date.

**E4.** `main.tex`, snippet `Transposed from accepted baseline` (line 651)
- OLD: `% Transposed from accepted baseline 6c16af4; proof is included in full.`
- NEW: (delete the line)
- Why: internal provenance note in a source file that goes to the publisher.

**E5.** `references.bib`, entry `paper-ii`
- OLD:
```bibtex
@misc{paper-ii,
  author       = {Maurizio Falconi},
  title        = {{Minimum central circles: an effective characterization of the global asymptotic constant}},
  howpublished = {{arXiv:2609.13630v3} gives the linear limit and its lower bound.
                  The \href{https://github.com/falker47/ringmin/blob/6157a64f7628e327b390d9ddd21dd3507d6035a2/paper_assets/journal_p2_sidma/main.pdf}{revised manuscript}
                  gives the square-radius limit, its lower bound and the sharper upper bounds},
  year         = {2026},
  doi          = {10.48550/arXiv.2609.13630}
}
```
- NEW:
```bibtex
@misc{paper-ii,
  author       = {Maurizio Falconi},
  title        = {{Minimum central circles: an effective characterization of the global asymptotic constant}},
  howpublished = {Preprint at \url{https://arxiv.org/abs/2609.13630}},
  year         = {2026},
  doi          = {10.48550/arXiv.2609.13630}
}
```
- Why: Springer's stated preprint format; removes the narrative and the link that names another journal. Valid only once the arXiv version containing the square-radius results is public (arXiv showed v3 as current today).

**E6.** `main.tex`, Section 10, snippet `dcg-`
- OLD:
```latex
The manifest lists the original files. Zenodo~\cite{ringmin-archive}
archives release \texttt{v1.1.0-dcg-}\allowbreak\texttt{presubmission}
under DOI
```
- NEW:
```latex
The manifest lists the certificate files. Zenodo~\cite{ringmin-archive}
archives a release of this repository
under DOI
```
- Why: the tag names another journal; the DOI identifies the archive without it. "original" is version talk.

### C.2 Front matter

**E7.** Keywords (line 52)
- OLD: `\keywords{circle packing, discrete geometry, computational geometry, traveling salesman problem, Monge matrices, certified computation}`
- NEW: `\keywords{global optimization, circle packing, computer-assisted proof, branch and bound, exact rational arithmetic, Monge matrices}`
- Why: the editor assigns by keywords; the first one should be the journal's subject.

**E8.** MSC (line 53)
- OLD: `\pacs[Mathematics Subject Classification (2020)]{52C26,52C15,05C85,90C27}`
- NEW: `\pacs[Mathematics Subject Classification (2020)]{90C26,90C57,52C15,52C26,65G30,68V05}`
- Why: adds the global-optimization, branch-and-bound and verified-computation codes; drops the weak 05C85. All six verified today.

**E9.** Abstract, snippet `Our exact certification method`
- OLD: `Our exact certification method↵applies to any finite list of at least three distinct positive integer radii.`
- NEW: `We treat this nonconvex global optimization problem by a certification method that applies to any finite list of at least three distinct positive integer radii and is checked in integer and rational arithmetic.`
- Why: names the problem class in sentence 2. Nothing new is claimed (Section 1 bullet 3 and Section 6 say the same).

**E10.** Abstract, snippet `rigorously↵enclosed angles and integer dynamic programming`
- OLD: `At the lower endpoint, rigorously↵enclosed angles and integer dynamic programming on induced cycles exclude↵every cyclic order.`
- NEW: `At the lower endpoint, rigorously enclosed angles and a branch-and-bound over cyclic orders, pruned by integer dynamic programming on induced cycles, exclude every cyclic order.`
- Why: the method of Section 6.3 is a branch-and-bound; say so where the editor reads first. Abstract grows to about 185 words.

### C.3 Introduction and related work

**E11.** Section 1, first paragraph, snippet `Dan posed the problem`
- OLD:
```latex
central radius be when the cyclic order and placement are both free?
For radii $1,\ldots,n$, Dan posed the problem and proposed
a pyramid order on \href{https://math.stackexchange.com/q/4619480}{Mathematics Stack Exchange}
in January 2023. Write
```
- NEW:
```latex
central radius be when the cyclic order and placement are both free?
This is a nonconvex global optimization problem: the non-overlap conditions
are reverse convex in the center coordinates~\cite{wang-gounaris}, and the
cyclic order is a combinatorial choice among $(n-1)!/2$ classes.
For radii $1,\ldots,n$ the problem was posed, together with a pyramid
order, on Mathematics Stack Exchange in January 2023~\cite{mse-question}.
The same radii are a standard benchmark family for packing unequal circles
into a smallest containing circle~\cite{addis,grosso,packomania}.
Write
```
- Why: states the problem class on page 1; turns a first-name attribution with a hidden link into a reference; ties the radii to a benchmark JOGO readers know. `(n-1)!/2` is the count already used in Section 6.3. **Author check:** I verified the bibliographic data and that packomania lists "Circles in a circle (r_i = i)"; that Addis et al. and Grosso et al. use radii `i` is from memory of those papers — confirm by reading them (Springer's citation policy requires it).

**E12.** Section 1, snippet `gives these endpoints`
- OLD: `Table~\ref{tab:brackets} gives these endpoints. The same method applies to`
- NEW: `Section~\ref{sec:results} gives these endpoints. The same method applies to`
- Why: tables must be cited in numerical order; this cited Table 2 before Table 1.

**E13.** Section 1, snippet `(Table~\ref{tab:quadratic}). We use`
- OLD: `(Table~\ref{tab:quadratic}). We use three properties of the geometry.`
- NEW: `(Section~\ref{sec:quadratic}). We use three properties of the geometry.`
- Why: same rule; this cited Table 5 second.

**E14.** Related work: insert a new paragraph after the sentence ending `indexed by a cyclic permutation.`
- OLD: (nothing)
- NEW:
```latex
In global optimization, circle packing is a standard nonconvex test
class~\cite{castillo,hifi}. For unequal circles in a smallest containing
circle, heuristic searches~\cite{addis,grosso,packomania} coexist with
exact branch-and-bound methods based on relaxations and symmetry
breaking~\cite{wang-gounaris,fischer-symmetry}. Interval branch-and-bound
gives computer-assisted proofs for equal circles~\cite{markot05,markot21}
and for a covering problem~\cite{cafieri-messine}. Our lower bound is
instead a combinatorial branch-and-bound over cyclic orders, pruned by a
Held--Karp dynamic program~\cite{held-karp,bellman}. Its certificate is
replayed in integer and rational arithmetic, in the spirit of exact
rational mixed-integer programming~\cite{cook-exact} and of verifiable
branch-and-bound certificates~\cite{vipr}.
```
- Why: positions the method against the journal's own literature in eight lines. Every statement about this paper restates Section 6.

**E15.** Section 1, companion paragraph, snippet `The revised companion paper`
- OLD: `The revised companion paper~\cite{paper-ii} proves`
- NEW: `The companion paper~\cite{paper-ii} proves`
- Why: "revised" is version talk.

**E16.** Section 1, companion paragraph, snippet `Figure~\ref{fig:ratios} places`
- OLD:
```latex
$C_2$ with $\CtwoLower\le C_2<\CtwoUpper$. Figure~\ref{fig:ratios} places
the bounds on $C_*$ and the upper bound on $C_2$ alongside the finite
brackets.
```
- NEW: `$C_2$ with $\CtwoLower\le C_2<\CtwoUpper$.`
- Why: figures must be cited in numerical order; this cited the fifth figure first. The sentence moves to Section 9 (E24).

**E30 (conditional on the decided remark).** Section 1, second bullet, snippet `Its first failures for $k=1,2,3$ occur at $8,13,17$, respectively.`
- OLD: `Its first failures for $k=1,2,3$ occur at $8,13,17$, respectively.`
- NEW: `Its first failures for $k=1,2,3$ occur at $8,13,17$, respectively; Remark~\ref{rem:allk} records the pattern for every $k$.`
- Why: answers "why only three?" on page 1 without stating a law that this paper does not prove. `rem:allk` stands for whatever label the remark receives. Leave the abstract unchanged.

### C.4 Body

**E17.** Section 2, snippet `has center $(R+a)(\cos\phi_a,\sin\phi_a)$. For`
- OLD: `has center $(R+a)(\cos\phi_a,\sin\phi_a)$. For $R,a,b>0$ put`
- NEW: `has center $(R+a)(\cos\phi_a,\sin\phi_a)$ (Figure~\ref{fig:kernel}). For $R,a,b>0$ put`
- Why: Figure 1 is never cited in the text.

**E18.** Section 3, snippet `$\sigma^*_4=(1,3,2,4)$ and $\sigma^*_7=(1,6,3,4,5,2,7)$.`
- OLD: `$\sigma^*_4=(1,3,2,4)$ and $\sigma^*_7=(1,6,3,4,5,2,7)$.`
- NEW: `$\sigma^*_4=(1,3,2,4)$ and $\sigma^*_7=(1,6,3,4,5,2,7)$; Figure~\ref{fig:seven} shows the latter with radii $1,\ldots,7$.`
- Why: Figure 2 is first cited in Section 8, after Figures 3 and 6. Check against the drawing that the order shown is this one.

**E19.** Figure order. Move the `figure` environment containing `\label{fig:deficits}` (now the last float of Section 9) to directly after the `figure` environment containing `\label{fig:eight}`, and rename the files so that file numbers follow the new order:
- OLD: `Fig4.pdf` = witness, `Fig5.pdf` = ratios, `Fig6.pdf` = deficits
- NEW: `Fig4.pdf` = deficits, `Fig5.pdf` = witness, `Fig6.pdf` = ratios, with the three `\includegraphics` arguments changed to match
- Why: with E16–E18 and E24 the figures are then cited in the order 1, 2, 3, 4, 5, 6, as the guidelines require. Side effect: the file-hash table in `MATH_DIFF.md`, `build.py` inputs and `tests/test_journal_p1_jogo.py` refer to the old names.

**E20.** Section 6, opening paragraph, snippet `the published endpoint pairs`
- OLD: `the published endpoint pairs and one witness order per size as inputs,`
- NEW: `the endpoint pairs of Table~\ref{tab:brackets} and one witness order per size as inputs,`
- Why: "published" suggests prior publication, which the journal excludes. Confirm these inputs are exactly the Table 2 endpoints.

**E21.** Section 6.3, snippet `Compute the↵forward dynamic program`
- OLD: `Compute the↵forward dynamic program`
- NEW: `Compute the↵forward Held--Karp dynamic program~\cite{held-karp,bellman}`
- Why: recurrence (dp) is the Held–Karp path recurrence; an optimization referee will ask for the attribution.

**E22.** Section 6.3, snippet `visited without a candidate cap.`
- OLD: `All remaining choices are↵visited without a candidate cap.`
- NEW: `All remaining choices are↵visited without a candidate cap, so the traversal is a depth-first↵branch-and-bound over skeleton orders with an exact integer bound.`
- Why: names the algorithm class in the journal's vocabulary; the preceding sentences already establish exactness of the bound.

**E23.** Section 8, snippet `in the finite preprint.`
- OLD: `Table~\ref{tab:regimes} records the numerical reconstructions↵in the finite preprint.`
- NEW: `Table~\ref{tab:regimes} records the numerical reconstructions↵reported in the preprint version of this paper (arXiv:2607.28654v2).`
- Why: "the finite preprint" is undefined; the reader must know it is this paper's own earlier version, not a separate publication.

**E25.** Table 4 caption, snippet `historical reconstructed`
- OLD: `\caption{Finite geometric interpretation of the historical reconstructed↵solutions (public finite preprint, arXiv:2607.28654v2).`
- NEW: `\caption{Geometric interpretation of the numerically reconstructed↵placements reported in the preprint version of this paper (arXiv:2607.28654v2).`
- Why: removes "historical", "public finite preprint"; same content.

**E24.** Section 9, after the sentence ending `in its rational upper witness.`
- OLD: (nothing)
- NEW: ` Figure~\ref{fig:ratios} places the bounds on $C_*$ and the upper bound on $C_2$ from the companion paper~\cite{paper-ii} alongside the finite brackets.`
- Why: destination of the sentence removed in E16; the figure sits in this section.

**E26.** Figure 5 (ratios) caption, snippet `from revised Paper~II`
- OLD: `bound on $C_2$ from revised Paper~II~\cite{paper-ii}.}\label{fig:ratios}`
- NEW: `bound on $C_2$ from the companion paper~\cite{paper-ii}.}\label{fig:ratios}`
- Why: "revised Paper II" is version talk and "Paper II" is never defined.

**E27.** Section 10, snippet `{Ringmin repository} contains`
- OLD: `The \href{https://github.com/falker47/ringmin}{Ringmin repository} contains`
- NEW: `The Ringmin repository (\url{https://github.com/falker47/ringmin}) contains`
- Why: the URL is invisible in print; a data-availability statement must show where the data are.

**E28.** Section 10, snippet `{general-radii implementation}`
- OLD: `The \href{https://github.com/falker47/ringmin/tree/d93fca92714fc9e59e69ed036fab734c9c5edb2d/paper_assets/general_radii}{general-radii implementation}↵includes the generator,`
- NEW: `The general-radii implementation, in \path{paper_assets/general_radii} of the same repository,↵includes the generator,`
- Why: the hidden link pins commit `d93fca9…` while the next sentence pins `\GeneralRadiiCommit`; one visible revision avoids a mismatch.

**E29 (conditional on the decided remark).** Appendix A, snippet `nor give an explicit formula for their onsets`
- OLD: `The proof does not assert the absence of equality for every $k\ge4$,↵nor give an explicit formula for their onsets.`
- NEW: `The proof given here does not assert the absence of equality for every $k\ge4$,↵nor give an explicit formula for their onsets; see Remark~\ref{rem:allk}.`
- Why: once a remark states the all-k law, the unchanged sentence reads as a contradiction.

### C.5 Declarations and bibliography

**E31.** Declarations block, from `\section*{Statements and Declarations}` to the line before `\bibliography{references}`
- OLD:
```latex
\section*{Statements and Declarations}
\paragraph{Funding and competing interests.} The author received no
specific funding for this work and declares no relevant financial or
non-financial competing interests.
\paragraph{Author contribution.} Maurizio Falconi is the sole author.
\paragraph{Data and code availability.} Section~\ref{sec:repro} identifies
the certificate inputs, the verifier and the archived software release.
\paragraph{Use of artificial intelligence.} OpenAI ChatGPT/Codex assisted
with mathematical exploration, software development, computational
experiments, manuscript drafting and repository organization. The author
takes responsibility for the research, text, proofs and code.
% author: add Claude (Anthropic) to this statement
```
- NEW:
```latex
\section*{Statements and Declarations}
\paragraph{Funding.} No funding was received for conducting this study.
\paragraph{Competing interests.} The author has no relevant financial or
non-financial interests to disclose.
\paragraph{Author contributions.} Maurizio Falconi is the sole author.
\paragraph{Data availability.} Section~\ref{sec:repro} identifies the
certificate inputs and the archived release.
\paragraph{Code availability.} Section~\ref{sec:repro} identifies the
generators and the standalone verifiers.
\paragraph{Ethics approval.} Not applicable.
\paragraph{Use of artificial intelligence.} OpenAI ChatGPT and Codex and
Anthropic Claude assisted with mathematical exploration, software
development, computational experiments, manuscript drafting and repository
organization. The proofs are written out in full in this paper, and the
computational claims are established by the standard-library verifiers of
Section~\ref{sec:repro}, which use integer and rational arithmetic only and
can be rerun by any reader. These tools are not authors. The author checked
this material and takes responsibility for the research, text, proofs and
code.
```
- Why: headings now match the journal's list; the AI paragraph is complete and supplies the "validation steps" that the Amber class requires; the reminder comment is gone. **The author must confirm that every clause is true**, in particular the list of tools and "the author checked this material". The two "No funding…" / "no relevant … interests" sentences are the journal's own sample wordings.

**E32.** `references.bib`, entry `supnick`
- OLD: `journal      = {The Annals of Mathematics},`
- NEW: `journal      = {Annals of Mathematics},`
- Why: the journal's name.

**E33.** `references.bib`: add the following entries (cited by E11, E14, E21). DOIs and metadata checked on Crossref today unless noted.

```bibtex
@misc{mse-question,
  author       = {Dan},
  title        = {{Circles of radius $1, 2, 3, \ldots, n$ all touch a middle circle. How to make the middle circle as small as possible?}},
  howpublished = {Mathematics Stack Exchange, question 4619480. \url{https://math.stackexchange.com/q/4619480}. Accessed 1 December 2026},
  year         = {2023}
}
% verified via api.stackexchange.com: title, owner display name "Dan", created 2023-01-16

@misc{packomania,
  author       = {Eckard Specht},
  title        = {{Packomania}},
  howpublished = {\url{http://www.packomania.com}. Accessed 1 December 2026},
  year         = {2026}
}
% verified: page live, lists "Circles in a circle (r_i = i)"

@article{wang-gounaris,
  author  = {Akang Wang and Chrysanthos E. Gounaris},
  title   = {{On tackling reverse convex constraints for non-overlapping of unequal circles}},
  journal = {Journal of Global Optimization},
  volume  = {80},
  pages   = {357--385},
  year    = {2021},
  doi     = {10.1007/s10898-020-00976-y}
}

@article{fischer-symmetry,
  author  = {Andreas Fischer and Tetyana Romanova and Petro Stetsyuk and Stanislav Tyvodar},
  title   = {{Symmetry breaking constraints for packing unequal circles into a minimal outer circle}},
  journal = {Journal of Global Optimization},
  year    = {2026},
  doi     = {10.1007/s10898-025-01584-4}
}
% online first 12 Jan 2026; no volume or pages on Crossref today — recheck at submission

@article{cafieri-messine,
  author  = {Sonia Cafieri and Fr{\'e}d{\'e}ric Messine},
  title   = {{Covering a rectangle with 6 circles: a reliable mathematical programming approach}},
  journal = {Journal of Global Optimization},
  volume  = {93},
  pages   = {733--745},
  year    = {2025},
  doi     = {10.1007/s10898-025-01557-7}
}

@article{grosso,
  author  = {A. Grosso and A. R. M. J. U. Jamali and M. Locatelli and F. Schoen},
  title   = {{Solving the problem of packing equal and unequal circles in a circular container}},
  journal = {Journal of Global Optimization},
  volume  = {47},
  pages   = {63--81},
  year    = {2010},
  doi     = {10.1007/s10898-009-9458-3}
}

@article{addis,
  author  = {Bernardetta Addis and Marco Locatelli and Fabio Schoen},
  title   = {{Efficiently packing unequal disks in a circle}},
  journal = {Operations Research Letters},
  volume  = {36},
  pages   = {37--42},
  year    = {2008},
  doi     = {10.1016/j.orl.2007.03.001}
}

@article{castillo,
  author  = {Ignacio Castillo and Frank J. Kampas and J{\'a}nos D. Pint{\'e}r},
  title   = {{Solving circle packing problems by global optimization: Numerical results and industrial applications}},
  journal = {European Journal of Operational Research},
  volume  = {191},
  pages   = {786--802},
  year    = {2008},
  doi     = {10.1016/j.ejor.2007.01.054}
}

@article{hifi,
  author  = {Mhand Hifi and Rym M'Hallah},
  title   = {{A Literature Review on Circle and Sphere Packing Problems: Models and Methodologies}},
  journal = {Advances in Operations Research},
  volume  = {2009},
  pages   = {150624},
  year    = {2009},
  doi     = {10.1155/2009/150624}
}

@article{held-karp,
  author  = {Michael Held and Richard M. Karp},
  title   = {{A Dynamic Programming Approach to Sequencing Problems}},
  journal = {Journal of the Society for Industrial and Applied Mathematics},
  volume  = {10},
  pages   = {196--210},
  year    = {1962},
  doi     = {10.1137/0110015}
}

@article{bellman,
  author  = {Richard Bellman},
  title   = {{Dynamic Programming Treatment of the Travelling Salesman Problem}},
  journal = {Journal of the ACM},
  volume  = {9},
  pages   = {61--63},
  year    = {1962},
  doi     = {10.1145/321105.321111}
}

@article{cook-exact,
  author  = {William Cook and Thorsten Koch and Daniel E. Steffy and Kati Wolter},
  title   = {{A hybrid branch-and-bound approach for exact rational mixed-integer programming}},
  journal = {Mathematical Programming Computation},
  volume  = {5},
  pages   = {305--344},
  year    = {2013},
  doi     = {10.1007/s12532-013-0055-6}
}

@incollection{vipr,
  author    = {Kevin K. H. Cheung and Ambros Gleixner and Daniel E. Steffy},
  title     = {{Verifying Integer Programming Results}},
  booktitle = {Integer Programming and Combinatorial Optimization},
  series    = {Lecture Notes in Computer Science},
  publisher = {Springer},
  address   = {Cham},
  pages     = {148--160},
  year      = {2017},
  doi       = {10.1007/978-3-319-59250-3_13}
}
% booktitle and address from memory; DOI, authors, title, series, pages, year from Crossref
```

Optional, verified, not cited by any edit above (add only if a sentence needs them):
```bibtex
@article{stoyan-yaskov,
  author  = {Yu. G. Stoyan and G. Yas'kov},
  title   = {{A mathematical model and a solution method for the problem of placing various-sized circles into a strip}},
  journal = {European Journal of Operational Research},
  volume  = {156},
  pages   = {590--600},
  year    = {2004},
  doi     = {10.1016/S0377-2217(03)00137-1}
}
@article{lopez-beasley,
  author  = {C. O. L{\'o}pez and J. E. Beasley},
  title   = {{A heuristic for the circle packing problem with a variety of containers}},
  journal = {European Journal of Operational Research},
  volume  = {214},
  pages   = {512--525},
  year    = {2011},
  doi     = {10.1016/j.ejor.2011.04.024}
}
```

**Count: 33 numbered edits** (E1–E33; E29 and E30 are conditional on the remark; E1 and E5 need a value or an event that only the author can supply).

### VOICE NOTES — would help, but the author should decide and write

| Where (snippet) | Sentence or item | Why |
|---|---|---|
| Title | "Exact global bounds for minimum central circles with prescribed integer radii" | Accurate, but "minimum central circles" is opaque and "global optimization" is absent. An alternative in the same register: "Certified global bounds for the smallest central circle touched by disks of prescribed integer radii". The arXiv title is different again; say so in the cover letter. |
| Section 1 heading: `The packing problem and its global bounds` | Section title | Most JOGO papers open with "Introduction". Harmless, but an editor scanning the outline finds no Introduction and no Conclusions. |
| No concluding section | — | Add five or six sentences: what is certified, what limits n = 14, what remains open (already in the "Scope" paragraph of Section 8, which could move there). I would not write it for him. |
| Related work, first sentence: `Szab\'o and coauthors~\cite{szabo-bounds} study bounds for the densest` | Opening of the literature review | After E14 the paragraph order could be: optimization positioning first, verified packing second, geometry context third. Reordering his sentences is his call. |
| Related work: `Hales and↵coauthors~\cite{hales} give a formal proof` | Kepler reference | Formal proof is a different kind of certification from this paper's; the sentence invites a comparison the paper does not make. |
| Section 6 opening: `the original certificate excludes every order` | "original" | Reads as project history. "The first certificate" or simply "the certificate" may suit, but it distinguishes two implementations and the choice of word is his. |
| Section 8, Table 4: `(paid placement)`, `(free placement)` | "Paid" / "free" | Private vocabulary, explained only in the caption. A sceptical editor reads Section 8 as uncertified numerics in an "exact" paper; consider reducing it to the first paragraph plus the Scope paragraph. |
| Section 10: `The author's recorded run checked 908 angle` | Run statistics | Fine as is; a referee would rather see time and hardware next to it (see below). |
| Appendix A title: `Self-contained seam theorem and proof` | "Self-contained" | Signals a transplanted text. The appendix repeats (2), Lemma 2.1 and the rank rule; a cut of about one page is possible but touches proof text. |
| Appendix A: `\textbf{Theorem (fixed-order seam criterion and persistence).}`, `\textbf{Lemma A.1`, `Appendix~A.5`, `Appendices~A.6.1 and A.6.2` | Hand-set headings and hard-coded cross-references | They render correctly today. Converting to environments and `\ref` is cosmetic but removes a fragility. |
| Notation | `L` (lower endpoint; also `k+n`), `N` (number of radii; also series cutoff 112), `T` (`T_{k,n}`; `T_\pm`; `T`), `D` (DP table; `D_n`; `D_{k,n}`), `S` (scale; slack `S_R(P)`), `q` (four meanings) | A referee will list these; none is wrong. |
| Preamble: `\pdfinfoomitdate=1` and the two lines after it | Reproducible-build primitives | Should compile on Editorial Manager (TeX Live 2018). If the system build fails, these are the first lines to drop. |
| Table source comments: `% Exact rational endpoints from the protected certificate; do not edit.` | Three comments | Harmless; "protected certificate" is internal vocabulary. |
| Captions | All end with a full stop | Guidelines: "nor is any punctuation to be placed at the end of the caption". Production fixes this. |
| `\email{maurizio.falconi47@gmail.com}` | Title page | Policy for unaffiliated authors: the e-mail is not captured "unless specifically requested". Add an ORCID if he has one. |

### RECORDED, NOT APPLIED — needs new computation, new mathematics or a new deposit

1. **Running times and hardware** for generating and for verifying each certificate (at least n = 12, 13, 14 in both families), and one sentence on what stops n = 15. The paper says only "traversal can still be factorial". This is the first thing a JOGO referee will ask.
2. **Baseline comparison**: the same instances given to a general-purpose global solver (the Fischer et al. 2026 paper uses BARON on comparable instances), to show what the specialised bound buys.
3. **Archive**: the Zenodo record predates the general-radii implementation, so the 24 general-radii certificates (all square-radius results) are reachable only through GitHub. A new Zenodo version covering both, cited by its own DOI, would also retire the "dcg" tag for good. No mathematics, but a new deposit.
4. **All-k seam law in the theorem itself** (decided otherwise: remark only). Putting the k ≥ 4 proof in the paper would lengthen Appendix A.
5. **Section 8**: certifying a floating circle at the optimum, or optimal contact graphs for n ≥ 8, is open and stated as open.
6. **Supplementary upload**: verifier plus certificates as "Online Resource 1" (`ESM_1.zip`) would let referees check without leaving the system. Needs a packaged file and one sentence in Section 10.
7. **arXiv**: cross-list arXiv:2607.28654 (primary cs.CG) to math.OC so that an editor who looks it up sees an optimization label. An arXiv action, not a manuscript edit.

---

## Part D — Submission kit

### D.1 Before pressing submit
- Revised Paper II is live on arXiv and its constants equal those in `numbers.tex`.
- `\GeneralRadiiCommit` holds a real SHA; the PDF no longer contains "[commit after merge]".
- AI statement confirmed by the author, clause by clause.
- Compare `sn-jnl.cls` and `sn-mathphys-num.bst` with the December 2024 package.
- Upload: `main.tex` (with `numbers.tex` inlined, as `build.py` does), `sn-jnl.cls`, `sn-mathphys-num.bst`, `references.bib` (or the `.bbl`), `Fig1.pdf`–`Fig6.pdf`, compiled PDF. No subfolders.
- Have ready: arXiv identifiers and the licence under which each preprint was posted (the policy asks for "DOI and licensing terms").
- Earlier rejections: not required by any rule fetched; do not mention them. If a form asks whether the manuscript was previously submitted to **this** journal, the answer is no.

### D.2 Cover letter (draft, from the manuscript only)

> Parma, [date]
>
> Professor Sergiy Butenko
> Editor-in-Chief, Journal of Global Optimization
>
> Dear Professor Butenko,
>
> I submit the manuscript "Exact global bounds for minimum central circles with prescribed integer radii" for publication in the Journal of Global Optimization.
>
> The paper treats a nonconvex packing problem: disks of prescribed distinct integer radii must touch a central circle externally, with disjoint interiors, and the central radius is to be minimized over all cyclic orders and placements. For radii 1, …, n and for radii 1², …, n², with 3 ≤ n ≤ 14, it certifies the global optimal value within a bracket of width 10⁻¹¹.
>
> The method is a certified branch-and-bound over cyclic orders. At the lower endpoint, outward-rounded angle enclosures and an integer dynamic program on induced cycles exclude every order, and a rational buffer keeps each exclusion strict above the endpoint. At the upper endpoint, rational Cartesian coordinates give a feasible placement. A standalone verifier replays both parts in integer and rational arithmetic, and a second implementation reproduces the twelve brackets for radii 1, …, n. Two structural results accompany the computation: the angular kernel is strictly anti-Monge, so Supnick's tour solves the adjacent-chain relaxation for arbitrary distinct radii; and for consecutive radii k, …, n a single seam deficit decides feasibility of that tour at the chain root, with first failures at n = 8, 13, 17 for k = 1, 2, 3. For radii 1, …, n the canonical order is globally optimal through n = 7.
>
> I believe the paper fits the journal. It gives computer-assisted global optimality certificates for a packing problem, in the line of the interval-based proofs for circle packing and covering that the journal has published, and it does so with a combinatorial bound and exact arithmetic rather than interval branch-and-bound.
>
> The manuscript has not been published and is not under consideration elsewhere. A preprint is available as arXiv:2607.28654, under the earlier title "Minimum central circles: chain order, seam obstructions, and exact finite certification" [licence: …]. The paper cites a separate companion manuscript on the asymptotic behaviour, arXiv:2609.13630 [status and licence: …]; the two do not overlap in results. Certificates and verifiers are public; Section 10 gives the repository revision and the archive DOI.
>
> I am the sole author. I received no funding and have no competing interests. My use of AI tools is declared in the Statements and Declarations.
>
> Yours sincerely,
> Maurizio Falconi
> Parma, Italy
> maurizio.falconi47@gmail.com

Notes: the bracketed fields are for the author. The companion paragraph satisfies the "mention any unpublished material … in a cover letter" rule. The fit paragraph assumes edits E9–E14 are in; without them the letter promises a framing the manuscript does not show. If reviewers are suggested, the guidelines want their identity verification "in the submission letter": append the list from D.5.

### D.3 Keywords
Global optimization · Circle packing · Computer-assisted proof · Branch and bound · Exact rational arithmetic · Monge matrices

### D.4 MSC 2020
90C26 (primary) · 90C57 · 52C15 · 52C26 · 65G30 · 68V05

### D.5 Declarations block (journal headings)
- **Funding.** No funding was received for conducting this study.
- **Competing interests.** The author has no relevant financial or non-financial interests to disclose.
- **Author contributions.** Maurizio Falconi is the sole author.
- **Data availability.** Section 10 identifies the certificate inputs and the archived release (Zenodo, DOI 10.5281/zenodo.22849826).
- **Code availability.** Section 10 identifies the generators and the standalone verifiers.
- **Ethics approval / Consent.** Not applicable.
- **Use of artificial intelligence.** As in edit E31, after the author's confirmation.

### D.6 Suggested reviewers (optional; public information only)

None of these is thanked in the manuscript (it has no acknowledgments). The author must remove anyone he has contacted or is connected with. Board members are left out on purpose: they are candidates for handling editor.

| Name | Affiliation (as verified) | Why relevant | Where verified today | E-mail |
|---|---|---|---|---|
| Mihály Csaba Markót | Faculty of Mathematics, University of Vienna (as printed on his 2021 JOGO article); ORCID 0000-0002-0747-6242 | Interval-method optimality proofs for circle packing; refs [2]–[4] of the draft | https://link.springer.com/article/10.1007/s10898-021-01086-z ; https://www.fwf.ac.at/en/research-radar/10.55776/P25648 | Not found on an institutional page fetched — use the ORCID. Current affiliation not confirmed (the University of Vienna person page I tried returned 404). |
| Sonia Cafieri | ENAC, Université de Toulouse, France (as printed on the 2025 JOGO article) | Rigorous interval-based global optimization for a geometric covering problem | https://link.springer.com/article/10.1007/s10898-025-01557-7 | Not found on a page fetched — use the article link. |
| Andreas Fischer | Institute of Numerical Mathematics, TU Dresden; Professor of Numerical Optimisation since 2002 | Unequal circles in a minimal circle, symmetry breaking (JOGO 2026) | https://tu-dresden.de/mn/math/numerik/fischer/die-professur/inhaber/kurzer-lebenslauf ; https://link.springer.com/article/10.1007/s10898-025-01584-4 | Not printed on the pages fetched. |
| Akang Wang | Shenzhen Research Institute of Big Data; listed as Associate Professor | Exact branch-and-bound for non-overlapping unequal circles (JOGO 2021) | https://www.sribd.cn/en/teacher/415 | wangakang@sribd.cn (printed on that page) |
| Eckard Specht | Maintainer of Packomania, which links to Otto-von-Guericke-Universität Magdeburg services | Curates best-known packings, including circles of radii `r_i = i` in a circle | http://www.packomania.com | An address is printed in the site footer, but the site is his own, not a university page; I leave it out. Give the site URL as identity verification. |

Dropped for lack of verification today: Vladimir Deineko (Monge/TSP; the Warwick Business School person page did not show him), Tetyana Romanova and Tiago Montanher (affiliations seen only on article pages; not checked further). Daniel Mathews is excluded as instructed.
