# P1 (JOGO) bibliography and link check

Checked on 2026-12-01. Read-only; no repository file was edited.

- Manuscript: `paper_assets/journal_p1_jogo/main.tex`, `numbers.tex`, `references.bib` in the checkout `scratchpad/wt/p1` (branch `fable/final-p1`, HEAD `9c973a83702e4e1042a00a9ef79630dea232ea55`).
- Sources fetched: Crossref API, DataCite API, OpenAlex API, Semantic Scholar API, zbMATH Open API, publisher pages (Springer, Cambridge, JoCG, Princeton UP), arXiv abs pages and PDFs, Zenodo API, Stack Exchange API, GitHub API (`gh api`, read-only), `git` on the checkout.
- Blocked to automated fetch (not bypassed): ScienceDirect (403), SIAM epubs (403), JSTOR (client challenge), zbMATH HTML (403), math.stackexchange.com HTML (403; the public Stack Exchange API was used instead).
- `references.bib` has 16 entries. All 16 are cited in `main.tex`. No uncited entry, no `\nocite`, no cited key missing from the .bib.

## 1. Most serious problems first

1. **`paper-ii`: the claims attributed to the companion paper are not in any public arXiv version.** The manuscript attributes to it `0.1405694688 < C_* < 0.140958576058`, convergence of `R_2^*(n)/n^3` and `(434+4√2)/(1587π) ≤ C_2 < 0.088581212993`. arXiv:2609.13630v3 (current, 11 Nov 2026) contains only the linear limit, the lower bound (Proposition 7: enclosure `.14056946887766098063257 < C_term + η_width`) and an upper bound `U_4` that is not stated as `0.140958576058`; it contains nothing on square radii. The remaining claims exist only in a GitHub PDF at commit `6157a64`, which (a) is not on `main`, (b) has no tag, (c) lives on unmerged branches (`codex/p2-sidma-major-revision` and descendants), (d) is already superseded on that branch (head `11cebb7` changes `main.pdf`), and (e) has a different title, "The minimum central circle for prescribed radius profiles". The single .bib entry therefore merges two documents with two titles under the arXiv title and the arXiv DOI, and puts two sentences of prose in `howpublished`. `numbers.tex` line 1 already records the dependency ("requires the revised Paper II on arXiv before submission").
2. **The general-radii material (all square-radius results and the second implementation) is not in the archived release and not on `main`.** `\GeneralRadiiCommit` expands to the literal text `[commit after merge]` and is printed in the PDF. The `\href` next to it points to `d93fca9`, which is 3 commits ahead of `main` and reachable only from open PRs (#9, #12, #14, #21). `paper_assets/general_radii/` does not exist on `main` (`c26400b`) or at the tag `v1.1.0-dcg-presubmission` (`8091966`), so the Zenodo DOI cited in the availability section does not contain the 24 general-radii certificates, their generator or their verifier. At HEAD the directory already differs from `d93fca9` (`README.md`, `certify_radii.py`; the `certificates/` tree is identical).
3. **`hales`: article number missing.** Forum of Mathematics, Pi is paginated by article number; the entry has no `pages`, so the reference renders as "Forum of Mathematics, Pi 5 (2017)". Correct: vol. 5, e2.
4. **Sources named in the text without a reference entry.** The Mathematics Stack Exchange question is only an `\href`; `arXiv:2607.28654v2` is plain text in the caption of Table 4. The arXiv record is now at v4 with a different title from v2 (see section 5).
5. **Incomplete metadata** in `klemz` (LNCS volume 9411), `szabo-bounds` (Applied Optimization volume 59, book subtitle), `tucker` (subtitle), `supnick` (journal form), `alt` (title capitalization), `ringmin-archive` (version).
6. **Wording of two attributions** (not errors of fact): "developed by Tucker" for a textbook; "study the Descartes circle theorem" understates a paper that generalizes the theorem to n circles around a central circle, which is this manuscript's configuration.
7. **Supnick 1957 could not be read directly** (JSTOR challenge page, no public review). The statement used is confirmed from the survey, which the manuscript cites for it.
8. **Dating.** `\date{September 19, 2026}` predates sources the manuscript relies on (arXiv:2609.13630v3 of 11 Nov 2026; commits of 19–22 Nov 2026).
9. **Open author note in the source.** `main.tex` line 646: `% author: add Claude (Anthropic) to this statement` (AI-use declaration not yet updated).

## 2. Entry table

Legend for "Attribution": OK-F = checked against full text; OK-A = checked against abstract or publisher description only; IND = primary not accessible, confirmed through a secondary source.

| Key | Exists (URL fetched) | Metadata | Attribution |
| --- | --- | --- | --- |
| `alt` | Y. https://jocg.org/index.php/jocg/article/view/3056 ; DataCite `api.datacite.org/dois/10.20382/jocg.v9i1a10` (Crossref has no record: DOI is DataCite) | Authors (7, order) OK; J. Comput. Geom. 9(1), 312–327, 2018 OK; DOI OK. Title is "Placing your coins on a shelf" (bib: "Placing your Coins on a Shelf"). `number = {1}` missing. | OK-A. Abstract: disks each touching the x-axis from above, no overlaps, minimize leftmost-to-rightmost extent. |
| `collins-stephenson` | Y. Crossref `10.1016/S0925-7721(02)00099-8`; Semantic Scholar record (abstract). ScienceDirect 403. | OK: Collins, Stephenson; Comput. Geom. 25(3), 233–256, 2003. Optional `number = {3}`. | OK-A. Abstract: packings realizing a specified tangency pattern; radii computed by an iterative process. |
| `hales` | Y. Crossref `10.1017/fmp.2017.1`; Cambridge Core article page. | Title, journal, vol. 5, 2017, DOI OK. **Article number `e2` missing.** "and others" stands for 21 further authors (22 in total). | OK-A. Abstract: formal proof of the Kepler conjecture in HOL Light and Isabelle (Flyspeck). |
| `klemz` | Y. Crossref; https://link.springer.com/chapter/10.1007/978-3-319-27261-0_36 | Authors, title, editors (Di Giacomo, Lubiw), pp. 433–446, 2015, Springer, Cham OK. **`volume = {9411}` missing** (LNCS 9411, GD 2015). | OK-A. Abstract: deciding whether a vertex-weighted planar graph has a disk contact representation with prescribed radii. |
| `markot05` | Y. Crossref `10.1137/S1052623403425617`; OpenAlex (abstract). SIAM page 403. | OK: Markót, Csendes; SIAM J. Optim. 16(1), 193–219, 2005. Optional `number = {1}`. | OK-A. Abstract: interval-analysis method; 28, 29 and 30 circles solved. |
| `markot19` | Y. Crossref; https://link.springer.com/article/10.1007/s10898-018-0711-5 | OK: Montanher, Neumaier, Markót, Domes, Schichl; J. Glob. Optim. 73(3), 547–565, 2019 (online 3 Oct 2018, issue March 2019). Optional `number = {3}`. Key name says "markot" but first author is Montanher (harmless). | OK-A. Abstract: smallest circle containing non-overlapping unit squares; interval methods; case of three squares solved. |
| `markot21` | Y. Crossref; https://link.springer.com/article/10.1007/s10898-021-01086-z | OK: Markót; J. Glob. Optim. 81(3), 773–803, 2021. Optional `number = {3}`. | OK-A. Abstract: optimality proofs for 31, 32, 33 circles; recalls that the 2005 study solved 28–30. |
| `mathews-zymaris` | Y. Crossref `10.1016/j.geomphys.2025.105458`; OpenAlex (abstract); arXiv:2310.11701 (preprint title "Spinors and Descartes' Theorem", single version). | OK: J. Geom. Phys. 212 (June 2025), article 105458. | OK-A, but understated: the paper generalizes Descartes' theorem to an n-flower of tangent circles around a central circle. |
| `paper-ii` | Y (two different documents). https://arxiv.org/abs/2609.13630 (v3 current); `git show 6157a64:paper_assets/journal_p2_sidma/main.tex` and GitHub blob URL (HTTP 200, 375,499 bytes). | Author OK; arXiv title OK for v1–v3; DOI resolves to the arXiv record. **Title is wrong for the linked revised manuscript** ("The minimum central circle for prescribed radius profiles"). `howpublished` holds prose. | OK-F for both documents taken together; **problem**: see section 1, item 1. v3 PDF read in full text; revised `main.tex` abstract and lines 26, 30, 77–78, 119, 158–163 read. |
| `ringmin-archive` | Y. https://zenodo.org/records/22849826 ; Zenodo API. | Title, creator, year (published 2026-09-19), DOI OK. Resource type Software; version `v1.1.0-dcg-presubmission`; concept DOI 10.5281/zenodo.22849825; single file `falker47/ringmin-v1.1.0-dcg-presubmission.zip`, 7,121,271 bytes. **Version missing in the entry.** | OK-F for the linear certificate and verifier (tag tree checked with git). **Problem**: does not contain `paper_assets/general_radii` (section 1, item 2). |
| `rump` | Y. Crossref `10.1017/S096249291000005X`; OpenAlex (abstract). Cambridge page 500. | OK: Acta Numerica 19, 287–449, 2010. | OK-A. Abstract: introduces verification methods and how they give rigorous results with floating-point arithmetic. |
| `stn` | Y. Crossref `10.1016/0004-3702(91)90006-6`; full text read from the authors' reprint https://ftp.cs.ucla.edu/pub/stat_ser/r113-L-reprint.pdf (3.06 MB). ScienceDirect 403. | OK: Dechter, Meiri, Pearl; Artif. Intell. 49(1–3), 61–95, 1991. Optional `number = {1--3}`. | OK-F. Theorem 3.1: a simple temporal problem is consistent iff its distance graph has no negative cycle; Section 3 applies Floyd–Warshall in O(n^3). The source credits Theorem 3.1 to Shostak, Liao–Wong and Leiserson–Saxe. |
| `supnick` | Y. Crossref `10.2307/1970124`; zbMATH Open API (Zbl 0078.16502). JSTOR page: client challenge. | Author, title, vol. 66, pp. 179–201, 1957, DOI OK (pages from zbMATH; Crossref has first page only). Journal is "Annals of Mathematics. Second Series", no. 1 (July 1957); bib has Crossref's "The Annals of Mathematics". | IND. Paper itself not readable. Statement confirmed in `survey` (next row). |
| `survey` | Y. Crossref `10.1137/S0036144596297514`; publisher's PDF read in full from the TU Eindhoven repository https://pure.tue.nl/ws/files/2373438/Metis148543.pdf (656 kB). | OK: Burkard, Deineko, van Dal, van der Veen, Woeginger; SIAM Review 40(3), 496–546, 1998. Optional `number = {3}`. | OK-F. See section 3. |
| `szabo-bounds` | Y. Crossref; https://link.springer.com/chapter/10.1007/978-1-4613-0295-7_14 ; book page https://link.springer.com/book/10.1007/978-1-4613-0295-7 | Authors, chapter title, editors, pp. 191–206, 2001, DOI OK. **`volume = {59}` missing**; book title is "Optimization Theory: Recent Developments from Mátraháza". Copyright line is Kluwer Academic Publishers 2001; Springer's own citation form is "Springer, Boston, MA". | OK-A. Abstract: review of densest packing of n equal circles in a square, new lower and upper bounds. |
| `tucker` | Y. Crossref `10.1515/9781400838974`; https://press.princeton.edu/books/hardcover/9780691147819/validated-numerics | Author, publisher, 2011 OK. **Subtitle missing**: "A Short Introduction to Rigorous Computations". The DOI is the e-book DOI (resolves to a Crossref co-access page); print ISBN 978-0-691-14781-9. | OK-A (publisher description: introductory textbook on validated numerics). Wording "developed by Tucker" is loose. |

Counts: 16 of 16 exist. Metadata checked against an authoritative record for 16 of 16. Attribution: 4 against full text (`stn`, `survey`, `paper-ii`, `ringmin-archive`), 11 against abstract or publisher description, 1 only indirectly (`supnick`). None unverifiable as to existence.

## 3. Attribution detail

Manuscript sentences are quoted from `main.tex`.

| Key | Line | Manuscript sentence | Finding |
| --- | --- | --- | --- |
| `szabo-bounds` | 89–90 | "Szabó and coauthors study bounds for the densest packing of equal disks in a square." | Matches title and abstract. |
| `markot05`, `markot21` | 91–92 | "Interval methods certified the unit-square packings for 28--30 equal circles [markot05] and subsequently for 31--33 [markot21]." | Both abstracts state exactly these instance ranges. |
| `markot19` | 92–93 | "Montanher and coauthors treat unit squares in a circle." | Matches. Only the three-square case is solved there; the sentence does not claim more. |
| `rump`, `tucker` | 93–95 | "Verification methods for rigorous numerical bounds are surveyed by Rump and developed by Tucker." | Rump: matches. Tucker: the book is an introductory text; suggest "presented in textbook form by Tucker". |
| `hales` | 95–97 | "Hales and coauthors give a formal proof for the three-dimensional Kepler packing problem." | Matches. |
| `collins-stephenson` | 100–101 | "Collins and Stephenson compute circle packings with prescribed tangencies" | Matches abstract. |
| `mathews-zymaris` | 101–102 | "Mathews and Zymaris study the Descartes circle theorem" | True but understated; the abstract's n-flower (n tangent circles around the exterior of a central circle, with an explicit equation for their curvatures) is close to this paper's necklace configuration. Suggest "generalize the Descartes circle theorem to n circles around a central circle". |
| `klemz` | 102–103 | "Klemz and coauthors consider recognition of weighted disk contact graphs." | Matches. |
| `alt` | 103–105 | "Alt and coauthors minimize the width of a family of disks tangent to a straight shelf." | Matches abstract. |
| `supnick`, `survey` | 106–108 | "Supnick's theorem and the survey of structured traveling salesman problems by Burkard and coauthors supply the tour ordering used below." | See next row. |
| `survey` | 202–204 | "For a symmetric Monge cost matrix, Supnick's extreme-tour theorem identifies this rank cycle as a maximum-cost tour; see the maximum-tour discussion in [survey]." | Correct. Survey Section 2.2.3 (p. 507) gives the max-TSP tour on Supnick matrices as ⟨1, n−1, 3, n−3, 5, n−5, …, n−2, 2, n, 1⟩ and credits Supnick; Proposition 2.13(i) (p. 508) says a symmetric Monge matrix is a Supnick matrix. Section 4.2.1 (p. 523) states the same tour is optimal for the minimization TSP on symmetric anti-Monge matrices and says Supnick proved it in 1957; this is the manuscript's case stated directly and would be a sharper pointer than "the maximum-tour discussion". Theorem 2.5 (p. 502) is the min-tour statement ⟨1,3,5,…,6,4,2⟩ and is not the one used. The survey's Monge and anti-Monge sign conventions agree with the manuscript's (survey p. 523: C is anti-Monge iff −C is Monge). I checked that the manuscript's list construction of σ*_N reproduces the survey's pattern for N = 3,…,11 and equals the brute-force minimum-angle tour for N = 3,…,10 (script `scratchpad/bibcheck/sigma_check.py`). No theorem number is cited in the manuscript, so there is no wrong number. |
| `stn` | 108–109 | "Dechter and coauthors provide the difference-constraint framework for testing a fixed order." | Correct (Theorem 3.1 and the Floyd–Warshall paragraph of Section 3). Section 4 of the manuscript uses the negative-cycle criterion and Floyd–Warshall without repeating the citation; a `\cite{stn}` at line 241–244 would attach the criterion to its source. |
| `paper-ii` | 111–114 | "The revised companion paper proves R*(n)=C_* n^2+o(n^2) with 0.1405694688<C_*<0.140958576058. For square radii it proves that R_2^*(n)/n^3 converges to a constant C_2 with (434+4√2)/(1587π) ≤ C_2 < 0.088581212993." | All four numbers match the abstract of `main.tex` at `6157a64` and the macros in `numbers.tex` at that commit. In arXiv v3 only the limit and the lower bound are present (the lower bound there is non-strict, `C_* ≥ C_term + η_width`, with the enclosure above, which implies the strict decimal inequality). The upper bound `0.140958576058` and both `C_2` statements are not in arXiv v3. |
| `paper-ii` | 594–596 | "The band bounds C_* and the dotted line is the upper bound on C_2 from revised Paper II." | Same finding. |
| `ringmin-archive` | 620–622 | "Zenodo archives release v1.1.0-dcg-presubmission under DOI 10.5281/zenodo.22849826." | Correct. Zenodo version string, GitHub release and tag all exist. The record's description still says the public finite paper "remains arXiv:2607.28654v2" (true on 19 Sep 2026, now v4). |

Statements with a source but no bibliography entry:

| Line | Manuscript sentence | Finding |
| --- | --- | --- |
| 61–63 | "For radii 1,…,n, Dan posed the problem and proposed a pyramid order on Mathematics Stack Exchange in January 2023." | Correct. Question 4619480, title "Circles of radius $1, 2, 3, ..., n$ all touch a middle circle. How to make the middle circle as small as possible?", asked by user Dan on 2023-01-16; the "Conjectured answer" with the pyramid-fashion order was added by Dan the same day (revision 5, 15:51 UTC). Dan's procedure sets circle 1 (and for larger n several small circles) aside and orders the rest; "proposed a pyramid order" is accurate. An answer by the manuscript's author was posted there on 2026-08-04. |
| 523–524 | "historical reconstructed solutions (public finite preprint, arXiv:2607.28654v2)" | Correct as a pinned version: v2 (15 Sep 2026) contains the regime table (full necklace 3–7; paid floater 8, 9; free floater 10–12; n=13; n=14 with {1,2}) and Proposition 10 (free vs. paid). The same table, in the manuscript's wording, is also in v4. |

### UQ-295

"UQ-295" is question ID 295 of the Stanford "Unsolved Questions (UQ)" benchmark ("UQ: Assessing Language Models on Unsolved Questions"), https://uq.stanford.edu/question/295 (HTTP 200). The page shows UQ ID 295, posted 1/16/2023, source Stack Exchange, with a link to math.stackexchange.com/questions/4619480, status Unsolved. The JOGO manuscript does not mention UQ at all (no occurrence of "UQ" in `main.tex`, `numbers.tex` or `references.bib`), so there is nothing to correct here. The label appears only in the arXiv v1/v2 sources in the repository (`paper_assets/ringmin_paper.tex` line 37 and `\bibitem{uq}`), where it is described as "question 295 in the UQ benchmark of unsolved Stack Exchange questions"; that description agrees with the page.

### Literature named in the task but absent from this manuscript

Specht's Packomania, Graham–Lubachevsky, Stephenson's book, and the software Arb/FLINT, python-flint, NumPy, SciPy, mpmath are not cited and not mentioned in `main.tex` or `references.bib`. Stephenson appears only through `collins-stephenson`; Szabó only through `szabo-bounds`. Section 7 of this report gives verified citation forms for the software in case it is added.

## 4. Corrected BibTeX entries

Entries not listed are correct as they stand (optional `number` fields are given in the table).

```bibtex
@article{alt,
  author       = {Helmut Alt and Kevin Buchin and Steven Chaplick and Otfried Cheong and Philipp Kindermann and Christian Knauer and Fabian Stehn},
  title        = {{Placing your coins on a shelf}},
  journal      = {Journal of Computational Geometry},
  volume       = {9},
  number       = {1},
  pages        = {312--327},
  year         = {2018},
  doi          = {10.20382/jocg.v9i1a10}
}

@article{hales,
  author       = {Hales, Thomas and Adams, Mark and Bauer, Gertrud and Dang, Tat Dat and Harrison, John and Hoang, Le Truong and Kaliszyk, Cezary and Magron, Victor and McLaughlin, Sean and Nguyen, Tat Thang and Nguyen, Quang Truong and Nipkow, Tobias and Obua, Steven and Pleso, Joseph and Rute, Jason and Solovyev, Alexey and Ta, Thi Hoai An and Tran, Nam Trung and Trieu, Thi Diep and Urban, Josef and Vu, Ky and Zumkeller, Roland},
  title        = {{A formal proof of the Kepler conjecture}},
  journal      = {Forum of Mathematics, Pi},
  volume       = {5},
  pages        = {e2},
  year         = {2017},
  doi          = {10.1017/fmp.2017.1}
}
% Minimal alternative: keep author = {Thomas Hales and others} and add pages = {e2}.

@incollection{klemz,
  author       = {Boris Klemz and Martin N{\"o}llenburg and Roman Prutkin},
  title        = {{Recognizing Weighted Disk Contact Graphs}},
  booktitle    = {Graph Drawing and Network Visualization},
  editor       = {Emilio {Di Giacomo} and Anna Lubiw},
  series       = {Lecture Notes in Computer Science},
  volume       = {9411},
  publisher    = {Springer International Publishing},
  address      = {Cham},
  pages        = {433--446},
  year         = {2015},
  doi          = {10.1007/978-3-319-27261-0_36}
}

@article{supnick,
  author       = {Fred Supnick},
  title        = {{Extreme Hamiltonian lines}},
  journal      = {Annals of Mathematics (2)},
  volume       = {66},
  number       = {1},
  pages        = {179--201},
  year         = {1957},
  doi          = {10.2307/1970124}
}

@incollection{szabo-bounds,
  author       = {P. G. Szab{\'o} and T. Csendes and L. G. Casado and I. Garc{\'i}a},
  title        = {{Packing Equal Circles in a Square I. --- Problem Setting and Bounds for Optimal Solutions}},
  booktitle    = {Optimization Theory: Recent Developments from M{\'a}trah{\'a}za},
  editor       = {F. Giannessi and P. Pardalos and T. Rapcs{\'a}k},
  series       = {Applied Optimization},
  volume       = {59},
  publisher    = {Springer US},
  address      = {Boston, MA},
  pages        = {191--206},
  year         = {2001},
  doi          = {10.1007/978-1-4613-0295-7_14}
}

@book{tucker,
  author       = {Warwick Tucker},
  title        = {{Validated Numerics: A Short Introduction to Rigorous Computations}},
  publisher    = {Princeton University Press},
  address      = {Princeton, NJ},
  year         = {2011},
  doi          = {10.1515/9781400838974}
}

@misc{ringmin-archive,
  author       = {Maurizio Falconi},
  title        = {{Ringmin: minimum central circle software and exact finite certificates}},
  howpublished = {Zenodo, version v1.1.0-dcg-presubmission},
  year         = {2026},
  doi          = {10.5281/zenodo.22849826}
}
% Replace version and DOI when a release containing paper_assets/general_radii is archived.
```

`paper-ii`: two forms, depending on timing.

```bibtex
% (a) Target form, once the revised Paper II is on arXiv (fill in version, title as posted):
@misc{paper-ii,
  author       = {Maurizio Falconi},
  title        = {{The minimum central circle for prescribed radius profiles}},
  howpublished = {arXiv:2609.13630v4 [math.MG]},
  year         = {2026},
  doi          = {10.48550/arXiv.2609.13630}
}

% (b) Until then, two entries, each with its own title, so that every claim points to a document that contains it:
@misc{paper-ii,
  author       = {Maurizio Falconi},
  title        = {{Minimum central circles: an effective characterization of the global asymptotic constant}},
  howpublished = {arXiv:2609.13630v3 [math.MG]},
  year         = {2026},
  doi          = {10.48550/arXiv.2609.13630}
}
@misc{paper-ii-revised,
  author       = {Maurizio Falconi},
  title        = {{The minimum central circle for prescribed radius profiles}},
  howpublished = {Revised manuscript of arXiv:2609.13630, \href{https://github.com/falker47/ringmin/blob/6157a64f7628e327b390d9ddd21dd3507d6035a2/paper_assets/journal_p2_sidma/main.pdf}{Ringmin repository, commit \texttt{6157a64}}},
  year         = {2026}
}
```

With form (b), line 111 would cite `paper-ii` for the limit and the lower bound on `C_*`, and `paper-ii-revised` for the upper bound on `C_*` and for both `C_2` statements (lines 113–114 and 596). The version tag `v4` in form (a) is an assumption about the next arXiv version number.

Optional new entries for the two sources that are now only in running text:

```bibtex
@misc{mse-dan,
  author       = {Dan},
  title        = {{Circles of radius $1, 2, 3, \ldots, n$ all touch a middle circle. How to make the middle circle as small as possible?}},
  howpublished = {Mathematics Stack Exchange, question 4619480, 16 January 2023, \url{https://math.stackexchange.com/q/4619480}},
  year         = {2023}
}

@misc{finite-preprint,
  author       = {Maurizio Falconi},
  title        = {{Arranging circles of radii $1,2,\ldots,n$ around a central circle: a Supnick TSP and certified finite optima}},
  howpublished = {arXiv:2607.28654v2 [cs.CG]},
  year         = {2026},
  doi          = {10.48550/arXiv.2607.28654}
}
% v3 and v4 of the same record carry the title
% "Minimum central circles: chain order, seam obstructions, and exact finite certification".
```

## 5. arXiv records as shown on arxiv.org (2026-12-01)

| Record | Current version | Title shown | History |
| --- | --- | --- | --- |
| arXiv:2607.28654 [cs.CG] (this paper's preprint) | **v4** | "Minimum central circles: chain order, seam obstructions, and exact finite certification" | v1 25 Jun 2026 and v2 15 Sep 2026: "Arranging circles of radii 1,2,...,n around a central circle: a Supnick TSP and certified finite optima". v3 9 Nov 2026 and v4 11 Nov 2026: current title. v4 comment: 18 pages; proofs and finite certificates unchanged. MSC 52C26, 52C15, 05C85, 90C27. No journal reference. |
| arXiv:2609.13630 [math.MG] (Paper II) | **v3** | "Minimum central circles: an effective characterization of the global asymptotic constant" | v1 12 Sep 2026, v2 9 Nov 2026, v3 11 Nov 2026; same title in all three. v3 comment: 9 pages, mathematical results unchanged, supplements S1 and S2 as ancillary files. Cross-list cs.CG. MSC 52C15, 52C26, 90C05. No journal reference. |

Notes. The JOGO manuscript's title ("Exact global bounds for minimum central circles with prescribed integer radii") is a third title, different from both arXiv titles of 2607.28654. The manuscript cites its own preprint as v2 (Table 4 caption) while v4 is current; Paper II at `6157a64` cites Paper I as `arXiv:2607.28654v4`.

## 6. Links, SHAs, tags, paths

### URLs

| Where | URL | Result |
| --- | --- | --- |
| `main.tex` 62 | https://math.stackexchange.com/q/4619480 | Resolves (redirect to `/questions/4619480/circles-of-radius-1-2-3-n-all-touch-a-middle-circle-how-to-make-the-m`). The HTML page returns 403 to non-browser clients; existence and content confirmed through `api.stackexchange.com` (HTTP 200). |
| `main.tex` 606 | https://github.com/falker47/ringmin | 200. Public, default branch `main`, MIT. |
| `main.tex` 622 | https://doi.org/10.5281/zenodo.22849826 | 302 → https://zenodo.org/records/22849826, 200. |
| `main.tex` 624 | https://github.com/falker47/ringmin/tree/d93fca92714fc9e59e69ed036fab734c9c5edb2d/paper_assets/general_radii | 200. Contents: `METHOD_NOTE.md`, `README.md`, `RESULTS.md`, `certificates/`, `certify_radii.py`, `quadratic_brackets.tex`, `verify_radii_certificate.py`. |
| `references.bib` (`paper-ii`) | https://github.com/falker47/ringmin/blob/6157a64f7628e327b390d9ddd21dd3507d6035a2/paper_assets/journal_p2_sidma/main.pdf | 200; blob 375,499 bytes. |
| `references.bib` | 16 DOIs | All 16 return 302 from doi.org to the expected publisher, arXiv or Zenodo target. `10.1515/9781400838974` goes to a Crossref co-access chooser. DOIs are written in lower case in the .bib (publisher forms use `S…`/`…X`); DOIs are case-insensitive, so this is cosmetic. |

Plain-text identifiers: `arXiv:2607.28654v2` (`main.tex` 524) → https://arxiv.org/abs/2607.28654v2 200; `arXiv:2609.13630v3` (`references.bib`) → https://arxiv.org/abs/2609.13630v3 200.

### Commits

Local `branch -r --contains` output can be stale because the fetch refspec covers only `main`; reachability from `main` was therefore also checked with `gh api repos/falker47/ringmin/compare/main...<sha>` and remote heads with `git ls-remote`.

| SHA | Where | `cat-file -t` | Relation to `origin/main` (`c26400b`) | Reachable from |
| --- | --- | --- | --- | --- |
| `6c16af422d1cb38641c62d43b6e0e547921b9ba9` | `\snapshot`, `main.tex` 20, printed at 608; short form in comment 651 | commit (2026-09-19, "Prove a self-contained journal fixed-order seam theorem") | ancestor of `main` (behind by 14) | `main`, tag `v1.1.0-dcg-presubmission`, many branches. Safe. |
| `d93fca92714fc9e59e69ed036fab734c9c5edb2d` | `\href`, `main.tex` 624 | commit (2026-11-19, "Replay general-radius coverage with independent finite oracles") | **not on `main`** (ahead by 3) | remote head `codex/p1-general-radii-certification` (exactly this commit) and descendants; open PRs #9, #12, #14, #21. Ancestor of the checkout HEAD. No tag. |
| `6157a64f7628e327b390d9ddd21dd3507d6035a2` | `\href`, `references.bib` `paper-ii` | commit (2026-11-22, "Restore the 1/8 antecedent and fix editorial slips in the SIDMA draft (#19)") | **not on `main`** (diverged: ahead 19, behind 1) | `codex/p2-sidma-major-revision` (head now `11cebb7`, where `main.pdf` and `main.tex` differ), `review/p2-square-radius-project`, `fable/*-p2`; PR #19 merged into the revision branch, PRs #18 and #22 open. Not an ancestor of the P1 checkout HEAD. No tag. |

### Tags

`git ls-remote --tags origin` lists: `final`, `v0.1-submission`, `v0.2`, `v1.0-arxiv-v1`, `v1.1.0-dcg-presubmission`.

| Tag | Where | Result |
| --- | --- | --- |
| `v1.1.0-dcg-presubmission` | `main.tex` 621 | Exists; lightweight tag at `80919666c3c54f8ce20cf66c456d413f6a2c075f` (2026-09-19). GitHub release of the same name exists (published 2026-09-19, not draft, not prerelease). The tag commit is a descendant of `\snapshot` (`6c16af4`), not equal to it; `verify_global_brackets.py` is byte-identical at `6c16af4`, at the tag, on `main` and at HEAD (blob `6dcc63b`). |

### Paths

| Path | Commit | Result |
| --- | --- | --- |
| `verify_global_brackets.py` | `6c16af4` | exists (blob) |
| `reproducibility/global_brackets/manifest.json` ("The manifest lists the original files") | `6c16af4`, tag | exists |
| `reproducibility/global_brackets/originals/source/ringmin_global_interval_candidate.json` | `6c16af4` | exists |
| `paper_assets/general_radii/` | `d93fca9`, HEAD | exists (tree). **Missing on `main` and at the tag.** |
| `paper_assets/general_radii/verify_radii_certificate.py` | `d93fca9`, HEAD | exists |
| `paper_assets/general_radii/certificates/linear_NN.json`, `quadratic_NN.json`, NN = 03…14 | `d93fca9`, HEAD | 24 of 24 exist at both; the `certificates` tree is identical at both (`5421870`). |
| `paper_assets/journal_p2_sidma/main.pdf` | `6157a64` | exists (375,499 bytes) |

### Digest

`main.tex` 616–619 prints the SHA-256 `6f6c15e1db037a3faadadc52893a9a90ae7b59d6d5b42e934c81c1a0abd21cc0`. Recomputed here from the `certificate` field of the tracked candidate JSON with the verifier's canonical form (sorted keys, compact separators, ASCII): identical. It also equals `PAYLOAD_SHA256` in `verify_global_brackets.py`. The run counts on lines 613–615 (908, 47, 540, 3,004, 6,008) match `ops/TASK-20260919__global_bracket_verifier/VERIFICATION_FINAL.json`; the verifier itself was not re-run for this check.

### Placeholders still to be filled

| Item | Where | State |
| --- | --- | --- |
| `\GeneralRadiiCommit` | `numbers.tex` 6; used `main.tex` 626 | Literal text `[commit after merge]`. The integration commit does not exist yet. The `\href` at 624 should be repointed to the same SHA when it is filled. |
| Paper II on arXiv | `numbers.tex` 1 (comment); `references.bib` `paper-ii` | Revised Paper II not yet on arXiv (current v3). Entry to be rewritten after posting. |
| Archive of the general-radii material | `main.tex` 620–632 | No tag, release or Zenodo version contains `paper_assets/general_radii`. A new tag and Zenodo version would be needed for the availability statement to cover the square-radius results. |
| AI-use statement | `main.tex` 646 (comment) | Author note pending. |
| Manuscript date | `main.tex` 24 | "September 19, 2026", earlier than cited material. |

## 7. Software citation forms (none is cited in this manuscript)

What the manuscript's pipeline uses, from the checkout: the two verifiers (`verify_global_brackets.py`, `verify_radii_certificate.py`) import only the Python standard library, as the text says. The general-radii generator `certify_radii.py` and the figure script import mpmath; the figure script also uses Matplotlib; `src/ringmin` uses NumPy, SciPy and mpmath; `independent_check/fable_proofcheck` uses python-flint (`flint.arb`). None of these is named in the manuscript. If the generator's dependence on mpmath is mentioned in Section 9, the forms below were checked today.

| Software | Recommended form (source fetched) |
| --- | --- |
| mpmath | https://mpmath.org/ gives: `@manual{mpmath, key={mpmath}, author={The mpmath development team}, title={mpmath: a {P}ython library for arbitrary-precision floating-point arithmetic (version 1.4.0)}, note={{\tt http://mpmath.org/}}, year={2026}}`. The repository pins mpmath 1.3.0 (`requirements.txt`, `general_radii/README.md`), so the version in the title should be 1.3.0, with that release's year. |
| FLINT | https://flintlib.org/citation.html gives: `@manual{flint, key={{FLINT}}, author={The {FLINT} team}, title={{FLINT}: {F}ast {L}ibrary for {N}umber {T}heory}, year={2026}, note={Version 3.6.0, \url{https://flintlib.org}}}`; use the version actually installed. |
| Arb | Same page: F. Johansson, "Arb: Efficient Arbitrary-Precision Midpoint-Radius Interval Arithmetic", IEEE Transactions on Computers 66(8), 1281–1292, 2017, doi 10.1109/TC.2017.2690633 (Crossref confirmed). |
| python-flint | No citation form found on the project README (https://github.com/flintlib/python-flint); cite the repository URL with the installed version, together with FLINT and Arb. |
| NumPy | C. R. Harris et al., "Array programming with NumPy", Nature 585(7825), 357–362, 2020, doi 10.1038/s41586-020-2649-2 (Crossref confirmed; 26 authors). |
| SciPy | P. Virtanen et al., "SciPy 1.0: fundamental algorithms for scientific computing in Python", Nature Methods 17(3), 261–272, 2020, doi 10.1038/s41592-019-0686-2 (Crossref confirmed). |
| Matplotlib | J. D. Hunter, "Matplotlib: A 2D Graphics Environment", Computing in Science & Engineering 9(3), 90–95, 2007, doi 10.1109/MCSE.2007.55 (Crossref confirmed). |

## 8. What was and was not read

- Full text read: `stn` (authors' reprint), `survey` (publisher PDF from the TU/e repository), arXiv:2609.13630v3 PDF, arXiv:2607.28654v2 and v4 PDFs (searched for the regime table and reference list), Paper II revised `main.tex` at `6157a64` (abstract and the lines carrying the constants), the Stack Exchange question with its revision history, answers and comments.
- Abstract or publisher description only: `alt`, `collins-stephenson`, `hales`, `klemz`, `markot05`, `markot19`, `markot21`, `mathews-zymaris`, `rump`, `szabo-bounds`, `tucker`.
- Not readable: Supnick 1957 itself (JSTOR). Its bibliographic data come from Crossref and zbMATH; its content is confirmed only through the survey.
- Not done: the Zenodo ZIP was not downloaded (7.1 MB); its contents were inferred from the tag tree in git. The exact verifier was not re-run.
