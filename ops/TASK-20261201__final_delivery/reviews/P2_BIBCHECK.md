# Paper II (SIDMA) bibliography and link check

Checked on 2026-12-01. Read-only; no file of the repository was changed.

- Manuscript: `paper_assets/journal_p2_sidma/` in the checkout `scratchpad/wt/p2`, branch `fable/final-p2`, HEAD `b999f9f2cd0f15617d41baafc99d33f3b4e62fbe` (2026-11-29).
- Files read: `main.tex`, `sections/{law,words,square_lower,worked_lp_example}.tex`, `shared.tex`, `numbers.tex`, `supplement.tex`, `SMindex.html`, `references.bib` (13 entries), `supplement-references.bib` (6 entries), plus `MATH_DIFF.md` and `build.py` for links.
- Sources fetched: Crossref, DataCite, doi.org handle API, zbMATH Open API, OpenAlex, arXiv abstract pages, arXiv API and arXiv source deposits (2607.28654 v1 and v4, 2609.13630 v1 and v3), jocg.org, Springer, GitHub (`gh api` and anonymous HTTP), Stack Exchange API, uq.stanford.edu, flintlib.org, mpmath.org, an author reprint of Dechter-Meiri-Pearl (UCLA), and the AMS front/end matter of Glasner's *Ergodic Theory via Joinings*.
- HTTP 206 in the tables means success: the request asked for the first 2 KB only.

## 1. Problems, most serious first

### P1. Three repository links are dead: tag `paper-ii-sidma-r1` does not exist (known), and the "frozen archive" it will serve is not the one arXiv v3 names

`main.tex`, section "Data and code availability", lines 280-292. All three return HTTP 404 today:

| Link text | URL | Path expected under the tag | At HEAD `b999f9f` | On `main` (`c26400b`) |
|---|---|---|---|---|
| frozen archive | `https://github.com/falker47/ringmin/raw/paper-ii-sidma-r1/paper_assets/paper_ii_journal/source_bundle.zip` | `paper_assets/paper_ii_journal/source_bundle.zip`, containing `lower_supplement/verify.py` | exists; zip contains `lower_supplement/verify.py` | missing |
| line-certificate package | `https://github.com/falker47/ringmin/tree/paper-ii-sidma-r1/paper_assets/line_upper` | `paper_assets/line_upper/verify_line_certificate.py`, `certificates/p1_n03200.json`, `certificates/p2_n03200.json`, the four-block calculation (`block_antiderivatives.py`, `verify_block_subdivision.py`) | all exist | missing |
| word-LP certificates | `https://github.com/falker47/ringmin/tree/paper-ii-sidma-r1/independent_check/p2_lp_example` | `independent_check/p2_lp_example/check_example.py`, `certificates.json` | exist | missing |

Consequences for where the tag can go:

- `main` contains none of the three paths, so a tag on `main` would leave all three links dead. The tag has to sit on the Paper II line. HEAD `b999f9f` is on the remote as `review/p2-square-radius-project` (the local branch `fable/final-p2` is not on the remote).
- The archive differs from the one cited by the arXiv record. Before commit `11cebb7` ("Point Paper II's repository links at the paper-ii-sidma-r1 release tag") the link was pinned to `4b3721df...`, where `source_bundle.zip` has SHA-256 `81923e4e76aaaed8180e3d3059d87adbe07022c0782b901ce24dba68f97bde50`. That is the hash printed in `anc/README.txt` of arXiv:2609.13630v3 and the commit linked from v3's main text. `4b3721d` is **not** an ancestor of HEAD. At HEAD the same path holds an older build (last changed in `7d25722`, 2026-11-03) with SHA-256 `99365502198e79003565adf3201dcbff5289ffd5a7713a690093db81788f5b9e`.
- The two zips have the same 39 member names. Seven members differ: `main.tex`, `main.pdf`, `README.md`, `MANIFEST.json`, `BUILD_REPORT.json`, `EDITORIAL_CHECKLIST.md`, `READINESS.md`. Everything under `lower_supplement/` is byte-identical in both and in `s1_support.zip`, so the instruction "run `python -I -S verify.py` from `lower_supplement/`" works with either. I did not run it.

Proposed fix: keep the archive link pinned to the commit the arXiv record names (`https://github.com/falker47/ringmin/raw/4b3721df8061f1992cfd242df69b1a0643216d8f/paper_assets/paper_ii_journal/source_bundle.zip`, HTTP 200 today), or state its SHA-256 in the text; create the tag on the Paper II line for the other two links, or pin them to `b999f9f` (`.../tree/b999f9f2cd0f15617d41baafc99d33f3b4e62fbe/paper_assets/line_upper` returns 200 today). The two directories are unchanged since the commits they were pinned to before (`git diff eb9467d HEAD -- paper_assets/line_upper` and `git diff e99cbd6 HEAD -- independent_check/p2_lp_example` are both empty).

### P2. No repository URL is visible anywhere in the printed article or supplement

The class option is `hidelinks` and every repository link is an `\href` with descriptive text. In the PDF the reader sees "frozen archive", "line-certificate package", "word-LP certificates", "Ringmin-squared, commit 1d0a5de", "versioned source deposit", "first edition", with no URL. The string `github.com/falker47/ringmin` occurs only inside `\href` targets.

In `supplement.tex` (lines 846-856) the "immutable scientific snapshot" is given as a bare SHA `3beb8d70c5b3748d370a92855847bdf574e5a14f` with no repository name or URL, and entries [SM1], [SM2], [SM3], [SM5] give only a relative path "of the scientific snapshot" and no year. A reader of the PDF cannot locate them.

Proposed fix: print the URLs with `\url{}` (see the corrected entries in section 4), and name the repository next to the snapshot SHA.

### P3. Supplement entry `paper` carries a title that is not the title of the arXiv record

`supplement-references.bib`: `title = {Ringmin asymptotic sequel}`. arXiv:2609.13630 is titled "Minimum central circles: an effective characterization of the global asymptotic constant" (all versions v1-v3). The entry also has no year and no version. Proposition 7 is "Explicit global lower bound" in v1 and in v3 (checked in both arXiv sources), so the pointer itself is right. The same working title appears in the frozen S1 text deposited with arXiv v3; the SIDMA supplement can correct its own bibliography without touching that frozen file.

### P4. The DOI printed for Walters does not resolve to a page

`10.1007/978-1-4612-5775-2` is registered at Crossref with matching metadata (Walters, *An Introduction to Ergodic Theory*, 1982, Graduate Texts in Mathematics), but `https://doi.org/10.1007/978-1-4612-5775-2` ends at `https://link.springer.com/10.1007/978-1-4612-5775-2` with HTTP 404 "Page Not Found" (also with a browser user agent, and at `link.springer.com/book/10.1007/978-1-4612-5775-2`). The live Springer page is `https://link.springer.com/book/9780387951522` (softcover, ISBN 978-0-387-95152-2, volume 79). The entry also omits the series and volume.

Proposed fix: drop the `doi` field and give series, volume and ISBN (section 4).

### P5. Supnick entry has no page range

`references.bib` `supnick`: no `pages`, no `number`. It prints as "Annals of Mathematics, 66 (1957), https://doi.org/10.2307/1970124". zbMATH (Zbl 0078.16502): "Ann. Math. (2) 66, 179-201 (1957)". Crossref gives volume 66, issue 1, first page 179. Paper I's own bibliography already has "(2) 66 (1957), 179-201".

### P6. The 14-digit four-block interval in Remark 6.2 rests on Arb through python-flint, and no software is cited

`main.tex` lines 146-154: "With the rational choice $\alpha=0.1093$ and slab lengths $(0.31903, 0.0437, 0.0058, 0.00005)$, their cost lies in $[0.14191330499527, 0.14191330499528]$."

`paper_assets/line_upper/NOTE.md` attributes that enclosure to "Exact switch signs and antiderivatives in Arb" ("Arb operates at 192 bits with outward rounding"), computed by `block_antiderivatives.py` (`from flint import arb, ctx`). The standard-library check `verify_block_subdivision.py` gives only $[0.1419133048777, 0.1419133051216]$. The data-availability paragraph says the line-certificate commands use "the Python standard library", which is true for `verify_line_certificate.py` but not for the four-block number.

The manuscript cites no software at all. Nothing else in the stated results needs a software citation: the two line certificates, S1 and the word-LP replay use the standard library only; the LP witnesses were "found by solving the finite LPs numerically" (docstring of `check_example.py`) and are then checked exactly; HiGHS, SciPy, NumPy and mpmath are not behind any number printed in the article (SciPy `linprog` and mpmath appear only in `paper_assets/paper_ii_journal/checks/`, the companion of the arXiv edition).

Proposed fix: either cite Arb and python-flint for the remark (entries in section 4), or quote the standard-library interval and say so. The comparison "The finite certificate in Proposition 6.1 improves this value" holds with either interval.

### P7. Description of the square-radius source

The cited file exists at the cited commit and its numbers match (section 2, `squared`). Three points on how it is described:

- "Ringmin-squared" is the repository name (`falker47/ringmin-squared`). The project calls itself "Power-Ringmin: Quadratic Radii". Its README asks: "When citing this repository, identify *Power-Ringmin: Quadratic Radii*, Maurizio Falconi, the GitHub repository and the relevant commit or version. No separate DOI or published Power-Ringmin paper is asserted here."
- It is an unrefereed Markdown research note in a public GitHub repository (MIT licence, no release, no tag, no DOI, no arXiv record). The cited commit `1d0a5de` (2026-11-04) is the current head of its `main`.
- The note carries no author line; authorship is stated in the repository README. Its dates are "Date: 2026-07-13, Last updated: 2026-07-21".

### P8. Minor metadata gaps (all optional under `siamplain`)

- `bhh`: issue 4 missing. Journal name is correct for 1959 (zbMATH: "Proc. Camb. Philos. Soc. 55, 299-327 (1959)"); Crossref lists the DOI under the journal's present name, "Mathematical Proceedings of the Cambridge Philosophical Society".
- `burkard`: issue 3 missing. `temporal`: issue 1-3 missing. `shelf`: issue 1 missing.
- `contact`: editors (E. Di Giacomo, A. Lubiw), address (Cham) and the proceedings subtitle are missing.
- `steele`: series missing (CBMS-NSF Regional Conference Series in Applied Mathematics, vol. 69; Philadelphia).
- `tucker`: subtitle missing ("A Short Introduction to Rigorous Computations"); address Princeton, NJ.
- `paperI`, `supp`: arXiv prints the titles with a lower-case word after the colon ("chain order, ...", "an effective characterization ..."). The .bib capitalises it, which `siamplain` keeps. Style only.
- `squared`: the entry's `note = {Bounds (22)--(23)}` repeats the optional argument of both `\cite` commands, so the article prints "[5, bounds (22)-(23)]" in the text and "Bounds (22)-(23)." again in the list.

### P9. Items named in the brief that are not in this manuscript

- Math StackExchange question 4619480 and "UQ-295": neither occurs in any file of `journal_p2_sidma/`. They belong to Paper I (v1 bibliography `\bibitem{mse}` and `\bibitem{uq}`; v4 text links the question). Both exist: the Stack Exchange API returns question 4619480, "Circles of radius $1, 2, 3, ..., n$ all touch a middle circle. How to make the middle circle as small as possible?", owner "Dan", created 2023-01-16, 2 answers; `https://uq.stanford.edu/question/295` (HTTP 200) shows the same question as UQ ID 295, status unsolved. Paper II credits the problem's origin only through Paper I.
- Commit `e99cbd6`: not cited at HEAD. See section 3.

## 2. Entry table

Abbreviations: CR = Crossref API, DC = DataCite API, Zbl = zbMATH Open API.

### `references.bib` (13 entries, all cited)

| Key | Exists (URL fetched) | Metadata | Attribution |
|---|---|---|---|
| `shelf` | Y. DC `https://api.datacite.org/dois/10.20382/jocg.v9i1a10`; `https://jocg.org/index.php/jocg/article/view/3056`; Zbl 1417.68221. The DOI is a DataCite DOI, so the Crossref API returns 404 for it; it resolves. | OK. Seven authors, order and spelling match. J. Comput. Geom. 9(1), 312-327, 2018. Add `number = {1}`. | OK. Sentence (`main.tex` 84-87): "Alt et al. approximate the minimum horizontal envelope within a factor $4/3$, solve it exactly in a class including positive radii with largest-to-smallest ratio below four, and prove NP-hardness even at bounded radius ratio." JoCG abstract: "approximate this problem within a factor of 4/3 ... exact algorithm for a special case which includes inputs where the ratio between the largest radius and the smallest radius is less than four ... NP-hard even when the ratio ... is at most 36." Read: abstract only. The arXiv v2 abstract says "at most four"; the journal version says "less than four", which is what the manuscript uses. |
| `bhh` | Y. CR `10.1017/s0305004100034095`; Zbl 0118.35601 | OK. Vol. 55, pp. 299-327, 1959. Issue 4 missing. First author is Jillian Beardwood. | OK. "The tour limits of [bhh, steele] use random point samples." Abstract (OpenAlex): the shortest closed path through n points in a bounded plane region of area v "is 'almost always' asymptotically proportional to √(nv)". Read: abstract only. |
| `burkard` | Y. CR `10.1137/s0036144596297514`; Zbl 1052.90597 | OK. Five authors match. SIAM Rev. 40(3), 496-546, 1998. Issue 3 missing. | OK, generic. "The chain-order theorem uses Supnick's traveling-salesman problem [supnick, burkard]." Abstract: a survey of polynomially solvable TSP cases. Read: abstract only; the section on Supnick matrices was not read. The claim is about Paper I, whose abstract says "Supnick's classical theorem supplies a fixed minimizing cyclic order". |
| `temporal` | Y. CR `10.1016/0004-3702(91)90006-6`; Zbl 0737.68070; author reprint `https://ftp.cs.ucla.edu/pub/stat_ser/r113-L-reprint.pdf` | OK. Artif. Intell. 49(1-3), 61-95, 1991. Issue missing. | OK. "Angular feasibility at fixed order is a difference-constraint problem [paperI, temporal]." Reprint, Section 3: each edge of the distance graph represents "the linear inequality $X_j-X_i\le a_{ij}$"; Theorem 3.1: an STP "is consistent if and only if its distance graph ... has no negative cycles". Paper I v4 source line 110: "difference constraints, as in temporal constraint networks". Read: abstract and Section 3. |
| `paperI` | Y. `https://arxiv.org/abs/2607.28654` and `/abs/2607.28654v1`, `/abs/2607.28654v4`; arXiv API; source deposits v1 and v4 | OK. Current public version is **v4** (11 Nov 2026), title "Minimum central circles: chain order, seam obstructions, and exact finite certification", author Maurizio Falconi, cs.CG. History as shown: v1 25 Jun 2026, v2 15 Sep 2026, v3 9 Nov 2026, v4 11 Nov 2026. v1 and v2 title: "Arranging circles of radii 1,2,...,n around a central circle: a Supnick TSP and certified finite optima". DOI resolves. | OK, five places. (1) `main.tex` 72-74: "the lower endpoint excludes the coefficient $1/8$ proposed in the first version of Paper I". v1 Conjecture: "$R^\ast(n)=\frac{n^2}{8}(1+o(1))$". (2) Proposition 7.1: "ruling out the proposed coefficient and the stronger estimate $n^2/8-R^\ast(n)=O(\sqrt n)$". v1: "We tentatively conjecture the stronger form $n^2/8-R^\ast(n)=O(\sqrt n\,)$." (3) 98-99: "treats chains of consecutive integer radii and certifies tight global brackets for $3\le n\le14$". v4 abstract: "rational brackets $L_n<R^*(n)\le U_n$ of exact width $10^{-11}$ for every $3\le n\le14$". (4) Figure caption: "Each interval has width $10^{-11}/n^2$" follows from (3). (5) difference constraints: see `temporal`. The note "The original conjecture is recorded in the first edition" links v1, correct. |
| `supp` | Y. `https://arxiv.org/abs/2609.13630` and `/abs/2609.13630v3`; `https://arxiv.org/src/2609.13630v3` (200, 787,569 bytes); source read | OK. Current public version is **v3** (11 Nov 2026), title "Minimum central circles: an effective characterization of the global asymptotic constant", math.MG with cs.CG cross-list. History: v1 12 Sep 2026, v2 9 Nov 2026, v3 11 Nov 2026. arXiv comment: "Standalone proof supplements S1 (14 pages) and S2 (13 pages) are supplied as ancillary PDFs". | OK, six places. (1) 60-62: "proved quadratic growth and a finite-word characterization of its coefficient". v3 Theorems 4 and 5. (2) Remark 6.2: "Reflected-block constructions with full geometric recovery appear in arXiv:2609.13630v3 and its supplement S2". v3 Theorem 6 "General block transfer"; S2 is titled "Reflected Blocks, Implicit Parameters, and Full Geometric Recovery". The rational parameters and the interval are this manuscript's own evaluation, not v3's $U_4$ (v3 defines $U_4$ through implicit parameters with $.1093<\widehat\alpha<.10931$ and gives no decimal value); the wording "With the rational choice" says so. See P6. (3) 206-207: "Proposition 7 of [supp]". v3 Proposition 7 is "Explicit global lower bound" (one shared theorem counter). (4) 228-229: "uniform finite error bounds ... supplied in S1 of [supp]". v3: "supplied in [lower]", which is S1. (5) `words.tex` 32-34: "these type limits were obtained in [supp] by applying subadditivity [Walters, Theorem 4.9] to the span plus one". v3: "$a_q=b(A_{k,q})+1$ is subadditive by unit-gap concatenation"; v3 proves the limit directly and does not cite Walters, which the sentence does not claim. (6) `shared.tex` title footnote: "An earlier version appeared as arXiv:2609.13630v3", link 200. S1 in the arXiv v3 deposit and in `s1_support.zip` are byte-identical (SHA-256 `ce376ae3...`). |
| `squared` | Y. `https://github.com/falker47/ringmin-squared/blob/1d0a5dea10cd09783a9c0e2d54ede79b790cce2b/research/ALL_N_LOWER_BOUND.md` (200 anonymously); raw file read (89,591 bytes, SHA-256 `a5b32177...`, equal to the pinned copy `independent_check/p2_squared/source/ALL_N_LOWER_BOUND.md` and to `PIN.txt`) | Title matches the file heading "All-n Bounds And Radius-One Insertion". Year 2026 OK. See P7 for the project name and status. | OK. (1) 78-79: "improving the previous bound $857/(3000\pi)$ on the limsup". (2) 158-166: "A sharper comparison is available in the Ringmin-squared project [bounds (22)-(23)] ... The cited lower endpoint is approximately $0.08818344$. The same source bounds the limsup above by $857/(3000\pi)$, approximately $0.09093052$." Source, tag (23): $\frac{434+4\sqrt2}{1587\pi}\le\liminf R_2^*(n)/n^3\le\limsup R_2^*(n)/n^3\le\frac{857}{3000\pi}$; tag (22) is the same with right endpoint $1/(2\pi)$. Recomputed: 0.0881834425 and 0.0909305242. (3) `square_lower.tex` 12: "We derive the lower endpoint of [(22)-(23)]". Same value and same $\alpha=(13-2\sqrt2)/23$ as the source's $\alpha_\infty$. The source defines $R_2^*(n)$ as the infimum of feasible central radii for radii $1^2,\ldots,n^2$, the same object. |
| `contact` | Y. CR `10.1007/978-3-319-27261-0_36`; Springer chapter page; Zbl 1471.68199; arXiv:1509.00720 | OK. LNCS 9411, pp. 433-446, 2015. Editors and address missing. | OK. "In weighted contact graphs [contact] the prescribed graph fixes the tangencies." Abstract: disks "touch each other if and only if the corresponding vertices are adjacent"; the question is whether the graph "can be realized such that the disks' radii coincide with the vertex weights". Read: abstract only. |
| `rump` | Y. CR `10.1017/s096249291000005x`; Zbl 1323.65046 | OK. Acta Numer. 19, 287-449, 2010. | OK, generic. "Our numerical bounds use directed arithmetic in the sense of [rump, tucker]." Abstract: "we introduce verification methods ... we emphasize how floating-point arithmetic is used." Read: abstract only. |
| `steele` | Y. CR `10.1137/1.9781611970029`; Zbl 0916.90233 | Series missing: CBMS-NSF Regional Conference Series in Applied Mathematics 69. | OK. Same sentence as `bhh`. Table of contents (OpenAlex): Chapter 2 includes "The Beardwood-Halton-Hammersly theorem". Read: contents only; the SIAM page returned 403. |
| `supnick` | Y. CR `10.2307/1970124`; Zbl 0078.16502 | **Pages missing: 179-201.** Issue 1, second series. | Not accessible. JSTOR returned a client challenge, which I did not attempt to pass; only bibliographic records were read. The claim attributed is generic (see `burkard`). |
| `tucker` | Y. CR `10.1515/9781400838974`; Zbl 1231.65077 | Subtitle missing. Princeton University Press, 2011, xii+138 pp. | Not accessible beyond the catalogue records. Generic claim (see `rump`); the subtitle "A Short Introduction to Rigorous Computations" is consistent with it. |
| `walters` | Y. CR record; Zbl 0475.28009; Springer page `https://link.springer.com/book/9780387951522` | **DOI landing page 404 (P4).** Series and volume missing: Graduate Texts in Mathematics 79, Springer-Verlag, New York, 1982, ix+250 pp. | Confirmed through a secondary source only. Sentence: `words.tex` 32-34 (quoted under `supp`). Glasner, *Ergodic Theory via Joinings* (AMS Surveys 101), Appendix A, Theorem A.1 (the subadditivity lemma): a subadditive sequence of non-negative numbers has $\lim a_n/n=\inf_n a_n/n$, "(See e.g. [257], Theorem 4.9.)", with [257] = "P. Walters, An introduction to ergodic theory, Springer-Verlag, New York, 1982". The book's own page was not read. The manuscript applies it to the non-negative sequence "span plus one", which fits. |

### `supplement-references.bib` (6 entries)

Only `squared` is cited at a point of the text (`sections/square_lower.tex` line 12). `paper`, `terminal`, `stability`, `crossing`, `limit` are listed through `\nocite` (`supplement.tex` line 860) and are never cited at a specific place; the text refers to them collectively ("The four source notes are identified in the bibliography", "The references identify provenance; no external proof ... is needed").

| Key | Exists | Metadata | Attribution |
|---|---|---|---|
| `paper` | Y. `https://arxiv.org/abs/2609.13630` (200) | **Title wrong (P3).** No year, no version. | OK. Abstract and Section 12: "This supplement reconstructs Proposition 7 of arXiv:2609.13630"; "The published target is `paper_assets/asymptotic_sequel/ringmin_asymptotic.tex`, Proposition 7". That file at HEAD is byte-identical (after LF normalisation) to the arXiv v1 source `ringmin_asymptotic.tex`; Proposition 7 is "Explicit global lower bound" in v1 and v3. The file does not exist at the snapshot commit `3beb8d7` (it was added the next day in `87a1632`); the text does not claim it does. |
| `terminal` | Y. `research/INDUCED_SUBSET_ASYMPTOTIC_LOWER_BOUND.md` at `3beb8d7`; GitHub blob URL 200 | Title matches the file's H1. Sections 5, 6, 7 exist. No year, no URL (P2). | Listed only. |
| `stability` | Y. `research/COMMON_CHAIN_QUANTITATIVE_STABILITY.md` at `3beb8d7`; URL 200 | Title matches. Sections 2-5 and 11.1-11.3 exist. No year, no URL. | Listed only. |
| `crossing` | Y. `research/THREE_LEVEL_COMMON_CHAIN.md` at `3beb8d7`; URL 200 | Title matches. Sections 7, 9, 11, 12 exist. No year, no URL. | Listed only. |
| `limit` | Y. `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md` at `3beb8d7`; URL 200 | Title matches. Sections 1-3 exist. No year, no URL. | Listed only. |
| `squared` | Same entry as in `references.bib` | Same | OK (see above). |

Entries never cited: none in `references.bib`. In `supplement-references.bib`, five entries are `\nocite`-only.

### Classical results used without a citation

None of these is an error; they are listed because the brief asked.

- Rearrangement inequality, Corollary 5.5 (`words.tex` 97-98): named, not cited.
- The identity between the mean distance of sorted samples and the integral of the difference of the distribution functions, and convergence of distribution functions at continuity points under weak convergence (proof of Theorem 3.2): argued in the text, not cited.
- A linear objective on a bounded rational polytope attains its minimum at a rational vertex; weak LP duality for the dual certificate (`words.tex` 62-64, 92-97): used, not cited.
- Machin's formula for $\pi$ (`main.tex` 139, `supplement.tex` 629): named, not cited.
- `supplement.tex` line 196 mentions a "Supnick cycle" only to say no theorem about it is needed; the supplement has no Supnick entry and needs none.
- No optimal-transport theorem is invoked by name; the "assignment dual" of S1 is proved in place.

## 3. Links, SHAs, tags and paths

Checkout: `scratchpad/wt/p2`, `origin = https://github.com/falker47/ringmin.git` (public, default branch `main`).

Remote tags (`git ls-remote --tags origin`): `final`, `v0.1-submission`, `v0.2`, `v1.0-arxiv-v1`, `v1.1.0-dcg-presubmission`. `paper-ii-sidma-r1` is absent (also `gh api .../git/ref/tags/paper-ii-sidma-r1` returns 404).

| Where | Item | Result |
|---|---|---|
| `main.tex` 281 | `.../raw/paper-ii-sidma-r1/paper_assets/paper_ii_journal/source_bundle.zip` | **404.** See P1. |
| `main.tex` 283 | `.../tree/paper-ii-sidma-r1/paper_assets/line_upper` | **404.** Path exists at HEAD. |
| `main.tex` 291 | `.../tree/paper-ii-sidma-r1/independent_check/p2_lp_example` | **404.** Path exists at HEAD. |
| `main.tex` 282, 284-288, 292 | `lower_supplement/verify.py`; `paper_assets/line_upper/verify_line_certificate.py`; `certificates/p1_n03200.json`; `certificates/p2_n03200.json`; `check_example.py` | All exist at HEAD (the first inside both `source_bundle.zip` and `s1_support.zip`). |
| `shared.tex` 7 | `https://arxiv.org/abs/2609.13630v3` | 200 |
| `references.bib` `paperI` | `https://arxiv.org/abs/2607.28654v1`; DOI `10.48550/arXiv.2607.28654` | 200; resolves to `arxiv.org/abs/2607.28654` |
| `references.bib` `supp` | `https://arxiv.org/src/2609.13630v3`; DOI `10.48550/arXiv.2609.13630` | 200 (`arXiv-2609.13630v3.tar.gz`); resolves |
| both .bib `squared` | `https://github.com/falker47/ringmin-squared/blob/1d0a5dea.../research/ALL_N_LOWER_BOUND.md`; short SHA `1d0a5de` | 200. The commit is in `falker47/ringmin-squared`, where it is the head of `main`; it is not an object of the `ringmin` checkout, as expected. |
| `references.bib` DOIs | `10.20382/jocg.v9i1a10`, `10.1017/s0305004100034095`, `10.1137/s0036144596297514`, `10.1016/0004-3702(91)90006-6`, `10.1007/978-3-319-27261-0_36`, `10.1017/s096249291000005x`, `10.1137/1.9781611970029`, `10.2307/1970124`, `10.1515/9781400838974` | All registered (doi.org handle API) and resolve to a publisher page (HTTP 200). |
| `references.bib` `walters` | `10.1007/978-1-4612-5775-2` | Registered, but the landing page is **404** (P4). |
| `supplement-references.bib` `paper` | `https://arxiv.org/abs/2609.13630` | 200 |
| `supplement-references.bib` | `research/INDUCED_SUBSET_ASYMPTOTIC_LOWER_BOUND.md`, `research/COMMON_CHAIN_QUANTITATIVE_STABILITY.md`, `research/THREE_LEVEL_COMMON_CHAIN.md`, `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md` | All exist at `3beb8d7` and at HEAD. `https://github.com/falker47/ringmin/blob/3beb8d70.../research/<file>` returns 200 for each. |
| `supplement.tex` 847 | SHA `3beb8d70c5b3748d370a92855847bdf574e5a14f` | Commit, 2026-09-11, "Prepare versioned asymptotic manuscript and final external review packet". Ancestor of HEAD and of `origin/main`. |
| `supplement.tex` 850 | `paper_assets/asymptotic_sequel/ringmin_asymptotic.tex` | Exists at HEAD. Does not exist at `3beb8d7`. |
| `supplement.tex` 591, 697, 710, 852-855; `SMindex.html` | `check_width_optimum.py`, `certificate.json`, `verify.py`, `DEPENDENCIES.md`, `MANIFEST.json`, `VERIFICATION.md`, `s1_support.zip`, `supplement.pdf` | All present: the six files inside `s1_support.zip` under `lower_supplement/`; the zip and the PDF in the manuscript folder. |
| `MATH_DIFF.md` | `.../tree/b70e280203b8261814de2eb669ed752b2b31a86c/paper_assets/journal_p2_sidma`; SHA `7dcad4f6c40ff0e48eb53cb7a8c6f5622d361509`; three relative links | 200; both commits exist and are ancestors of HEAD; the relative targets exist at HEAD. |
| `numbers.tex`, `build.py` | no URL, SHA or tag | - |

### Commit `e99cbd6`

`e99cbd6a3dafdb6d6ddc26592b02ca2e703cd5d0`, 2026-11-21, "Integrate the square-radius proof and certified word LP example into the SIDMA draft".

- Not cited in any manuscript file at HEAD.
- It was cited in `paper_assets/journal_p2_sidma/main.tex` line 290 on `origin/review/p2-sidma-editorial-fixes` (`f706b15`), as the target of the "word-LP certificates" link (`.../tree/e99cbd6.../independent_check/p2_lp_example`, HTTP 200 today). Commit `11cebb7` replaced it by the tag URL.
- Other mentions: `ops/TASK-20261201__final_delivery/PLAN.md` line 55 and `TASK_LOG.md` line 34 on `integration/final-delivery` (the main checkout).
- Remote branches containing it (from `git ls-remote --heads origin`, tested with `git merge-base --is-ancestor`): `codex/p2-sidma-major-revision`, `fable/p2-test-std-handles`, `fable/proofcheck-p2`, `fable/proofcheck-precision-p2`, `review/p2-sidma-editorial-fixes`, `review/p2-square-radius-project`. The local branch `fable/final-p2` (HEAD) also contains it. Not in `main`, not under any tag.

## 4. Corrected BibTeX entries

### `references.bib`

```bibtex
@article{supnick,
  author = {F. Supnick},
  title = {Extreme {Hamiltonian} lines},
  journal = {Annals of Mathematics (2)},
  volume = {66},
  number = {1},
  year = {1957},
  pages = {179--201},
  doi = {10.2307/1970124}
}

@book{walters,
  author = {P. Walters},
  title = {An Introduction to Ergodic Theory},
  series = {Graduate Texts in Mathematics},
  volume = {79},
  publisher = {Springer-Verlag},
  address = {New York},
  year = {1982},
  isbn = {978-0-387-95152-2}
}

@misc{squared,
  author = {M. Falconi},
  title = {All-$n$ bounds and radius-one insertion},
  year = {2026},
  howpublished = {Research note in \emph{Power-Ringmin: Quadratic Radii}, repository \texttt{falker47/ringmin-squared}, commit \texttt{1d0a5de}},
  note = {\url{https://github.com/falker47/ringmin-squared/blob/1d0a5dea10cd09783a9c0e2d54ede79b790cce2b/research/ALL_N_LOWER_BOUND.md}}
}

@misc{paperI,
  author = {M. Falconi},
  title = {Minimum central circles: Chain order, seam obstructions, and exact finite certification},
  howpublished = {arXiv:2607.28654v4},
  year = {2026},
  doi = {10.48550/arXiv.2607.28654},
  note = {The original conjecture is recorded in the first version, \url{https://arxiv.org/abs/2607.28654v1}}
}

@misc{supp,
  author = {M. Falconi},
  title = {Minimum central circles: An effective characterization of the global asymptotic constant},
  howpublished = {arXiv:2609.13630v3, with supplements S1 and S2},
  year = {2026},
  doi = {10.48550/arXiv.2609.13630},
  note = {Source deposit: \url{https://arxiv.org/src/2609.13630v3}}
}

@article{shelf,
  author = {H. Alt and K. Buchin and S. Chaplick and O. Cheong and P. Kindermann and C. Knauer and F. Stehn},
  title = {Placing your coins on a shelf},
  journal = {Journal of Computational Geometry},
  volume = {9},
  number = {1},
  year = {2018},
  pages = {312--327},
  doi = {10.20382/jocg.v9i1a10}
}

@article{bhh,
  author = {J. Beardwood and J. H. Halton and J. M. Hammersley},
  title = {The shortest path through many points},
  journal = {Proceedings of the Cambridge Philosophical Society},
  volume = {55},
  number = {4},
  year = {1959},
  pages = {299--327},
  doi = {10.1017/S0305004100034095}
}

@article{burkard,
  author = {R. E. Burkard and V. G. Deineko and R. van Dal and J. A. A. van der Veen and G. J. Woeginger},
  title = {Well-solvable special cases of the traveling salesman problem: A survey},
  journal = {SIAM Review},
  volume = {40},
  number = {3},
  year = {1998},
  pages = {496--546},
  doi = {10.1137/S0036144596297514}
}

@article{temporal,
  author = {R. Dechter and I. Meiri and J. Pearl},
  title = {Temporal constraint networks},
  journal = {Artificial Intelligence},
  volume = {49},
  number = {1--3},
  year = {1991},
  pages = {61--95},
  doi = {10.1016/0004-3702(91)90006-6}
}

@incollection{contact,
  author = {B. Klemz and M. N{\"o}llenburg and R. Prutkin},
  title = {Recognizing weighted disk contact graphs},
  booktitle = {Graph Drawing and Network Visualization (GD 2015)},
  editor = {E. Di Giacomo and A. Lubiw},
  series = {Lecture Notes in Computer Science},
  volume = {9411},
  publisher = {Springer},
  address = {Cham},
  year = {2015},
  pages = {433--446},
  doi = {10.1007/978-3-319-27261-0_36}
}

@book{steele,
  author = {J. M. Steele},
  title = {Probability Theory and Combinatorial Optimization},
  series = {CBMS-NSF Regional Conference Series in Applied Mathematics},
  volume = {69},
  publisher = {SIAM},
  address = {Philadelphia},
  year = {1997},
  doi = {10.1137/1.9781611970029}
}

@book{tucker,
  author = {W. Tucker},
  title = {Validated Numerics: A Short Introduction to Rigorous Computations},
  publisher = {Princeton University Press},
  address = {Princeton, NJ},
  year = {2011},
  doi = {10.1515/9781400838974}
}
```

`rump` needs no change. With the `squared` entry above, write `\cite[(22)--(23)]{squared}` in the text as now; the page reference no longer appears twice.

### `supplement-references.bib`

```bibtex
@misc{paper,
  author = {M. Falconi},
  title = {Minimum central circles: An effective characterization of the global asymptotic constant},
  howpublished = {arXiv:2609.13630v3},
  year = {2026},
  doi = {10.48550/arXiv.2609.13630},
  note = {Proposition 7}
}

@misc{terminal,
  author = {M. Falconi},
  title = {Optimized induced-terminal-subset asymptotic lower bound},
  year = {2026},
  note = {Sections 5--7. \url{https://github.com/falker47/ringmin/blob/3beb8d70c5b3748d370a92855847bdf574e5a14f/research/INDUCED_SUBSET_ASYMPTOTIC_LOWER_BOUND.md}}
}

@misc{stability,
  author = {M. Falconi},
  title = {Quantitative stability for one common pair of terminal chain tours},
  year = {2026},
  note = {Sections 2--5 and 11.1--11.3. \url{https://github.com/falker47/ringmin/blob/3beb8d70c5b3748d370a92855847bdf574e5a14f/research/COMMON_CHAIN_QUANTITATIVE_STABILITY.md}}
}

@misc{crossing,
  author = {M. Falconi},
  title = {A three-level common-chain lower bound from two shared cutoff budgets},
  year = {2026},
  note = {Sections 7, 9 and 11--12. \url{https://github.com/falker47/ringmin/blob/3beb8d70c5b3748d370a92855847bdf574e5a14f/research/THREE_LEVEL_COMMON_CHAIN.md}}
}

@misc{limit,
  author = {M. Falconi},
  title = {The global asymptotic limit and finite-word variational certificates},
  year = {2026},
  note = {Sections 1--3. \url{https://github.com/falker47/ringmin/blob/3beb8d70c5b3748d370a92855847bdf574e5a14f/research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md}}
}
```

`squared`: same corrected entry as in `references.bib`.

### Software entries, if P6 is fixed by citing

Forms taken from the projects' own pages (`https://flintlib.org/citation.html`, the python-flint README, Crossref for the Arb paper).

```bibtex
@article{arb,
  author = {F. Johansson},
  title = {Arb: Efficient arbitrary-precision midpoint-radius interval arithmetic},
  journal = {IEEE Transactions on Computers},
  volume = {66},
  number = {8},
  year = {2017},
  pages = {1281--1292},
  doi = {10.1109/TC.2017.2690633}
}

@misc{pythonflint,
  author = {F. Johansson and others},
  title = {python-flint: {P}ython bindings for {FLINT} and {A}rb},
  year = {2026},
  note = {Version 0.9.0, \url{https://github.com/flintlib/python-flint}}
}
```

The repository's CI pins `python-flint==0.9.0` (released 2026-07-03). python-flint publishes no citation file; its README names Fredrik Johansson as author, so the author field above is my wording. FLINT's own recommended form is "The FLINT team. FLINT: Fast Library for Number Theory, 2026. Version 3.6.0, https://flintlib.org."; I did not determine which FLINT version the 0.9.0 wheel bundles.

For reference, the recommended forms of the packages that the article does not need to cite: HiGHS, Q. Huangfu and J. A. J. Hall, "Parallelizing the dual revised simplex method", Math. Program. Comput. 10(1) (2018), 119-142, doi 10.1007/s12532-017-0130-5; SciPy, P. Virtanen et al., "SciPy 1.0: fundamental algorithms for scientific computing in Python", Nature Methods 17 (2020), 261-272, doi 10.1038/s41592-019-0686-2; NumPy, C. R. Harris et al., "Array programming with NumPy", Nature 585 (2020), 357-362, doi 10.1038/s41586-020-2649-2; mpmath, "The mpmath development team, mpmath: a Python library for arbitrary-precision floating-point arithmetic", http://mpmath.org/ (the Crossref records of the three papers were fetched; the mpmath form is from mpmath.org).

## 5. Counts and limits

- Entries: 13 in `references.bib`, 6 in `supplement-references.bib`; 18 distinct works (`squared` is in both).
- Existence confirmed by a fetched page or record: 18 of 18.
- Metadata: 4 entries need a correction (`supnick` pages, `walters` DOI and series, `paper` title, `squared` description); the 4 snapshot notes (`terminal`, `stability`, `crossing`, `limit`) need a URL and a year; 7 have optional additions (`shelf`, `bhh`, `burkard`, `temporal`, `contact`, `steele`, `tucker`); `rump`, `paperI`, `supp` are correct, apart from the hidden links of P2 for the last two.
- Attribution, 13 entries of `references.bib`: 10 confirmed against the source text or abstract (`shelf`, `bhh`, `burkard`, `temporal`, `paperI`, `supp`, `squared`, `contact`, `rump`, `steele`); 1 confirmed through a secondary source only (`walters`, Theorem 4.9); 2 not accessible, with only generic claims attached (`supnick`, `tucker`). Supplement: the Proposition 7 pointer of `paper` and the use of `squared` are confirmed; the 4 notes are listed only, so there is no claim to check. No over-claim or wrong theorem number was found.
- Not read in full: every journal article other than Dechter-Meiri-Pearl was checked from its abstract or contents list, not from the body.
- Not done: no script of the repository was run; `main.pdf` and `supplement.pdf` were read only for their reference lists.
