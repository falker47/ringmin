# P2_NEWREFS — check of the ten new references (EDITOR_P2 B5, C4, C5, C6, C16)

Date of all fetches: 2026-12-01. Read-only. Nothing in the manuscript or in EDITOR_P2.md was edited.
Raw fetched material is in `bibcheck/raw/`, `bibcheck/dl_fekete/`, `bibcheck/dl_vallender/`, `bibcheck/dl_addis/`, `bibcheck/dl_gg/` (same scratchpad).

Evidence passages are given as close paraphrase plus locator (and formulas verbatim); only one passage is quoted literally, to stay within quoting limits on copyrighted text. Every paraphrase can be checked against the saved raw file named in the row.

## 0. Result in one screen

- All ten records exist; every DOI resolves in Crossref and all fields in B5 agree with Crossref. No wrong author, title, venue, volume, issue, page or year.
- Metadata to add or fix: `yukich` (LNM volume 1675), `fekete` (issue 1), `delavegalueker` (brace the compound surname), `vallender` (journal name uses "&"). Details in section 3.
- Clauses not supported as written: **(f) Fekete** (the general lemma is not stated in the 1923 paper; only its argument, in a special case) and **(e) "smallest container ... standard benchmark"** for `castillo` (abstract supports less than the sentence says).
- Clauses supported only through a secondary source because the body is paywalled: **(c)** grouping in `delavegalueker` and grouping/rounding in `karmarkarkarp`.

## 1. Metadata table

Source of comparison: Crossref REST API `api.crossref.org/works/<doi>` for every row, plus the second source named.

| key | exists | authors | title | venue / vol / issue / pages / year | DOI | second source | verdict |
|---|---|---|---|---|---|---|---|
| gilmoregomory | yes | P. C. Gilmore; R. E. Gomory | match (Crossref capitalises as title case) | Operations Research 9(6), 849–859, Nov–Dec 1961 | 10.1287/opre.9.6.849 ok | JSTOR cover sheet of the article (course-hosted copy) | OK |
| delavegalueker | yes | W. Fernandez de la Vega; G. S. Lueker (Crossref family name = "Fernandez de la Vega") | match ("1 + ε") | Combinatorica 1(4), 349–355, Dec 1981 | 10.1007/BF02579456 ok | Springer landing page meta tags | OK; BibTeX name parsing fix |
| karmarkarkarp | yes | Narendra Karmarkar; Richard M. Karp | match | "23rd Annual Symposium on Foundations of Computer Science (sfcs 1982)", IEEE, pp. 312–320, Chicago IL, 3–5 Nov 1982 | 10.1109/SFCS.1982.61 ok | OpenAlex record (pages 312–320) | OK; booktitle as in B5 is the Crossref/IEEE title |
| rheetalagrand | yes | Wansoo T. Rhee; Michel Talagrand | match | SIAM J. Comput. 18(1), 139–151, Feb 1989 | 10.1137/0218009 ok | Crossref search listing of the whole series | OK |
| fekete | yes | M. Fekete | match | Math. Z. 17, **issue 1**, 228–249, Dec 1923 | 10.1007/BF01504345 ok | Springer meta tags; EuDML doc 167739; GDZ scan (p. 228 title page read) | OK; add `number = {1}` (optional) |
| steele1981 | yes | J. Michael Steele | match | Ann. Probab. 9(3), 365–376, June 1981 | 10.1214/aop/1176994411 ok | — (Project Euclid page returned empty to the fetcher) | OK |
| yukich | yes | Joseph E. Yukich | match | Lecture Notes in Mathematics, **vol. 1675**, Springer, Berlin Heidelberg, 1998, x+154 pp., ISBN 978-3-540-63666-3 | 10.1007/BFb0093472 ok | Springer book page ("LNM, volume 1675") | add `volume = {1675}` |
| addis | yes | Bernardetta Addis; Marco Locatelli; Fabio Schoen | match | Oper. Res. Lett. 36(1), 37–42, Jan 2008 | 10.1016/j.orl.2007.03.001 ok | OpenAlex; Optimization Online preprint | OK |
| castillo | yes | Ignacio Castillo; Frank J. Kampas; János D. Pintér | match | European J. Oper. Res. 191(3), 786–802, Dec 2008 | 10.1016/j.ejor.2007.01.054 ok | RePEc/IDEAS record | OK |
| vallender | yes | S. S. Vallender (MathNet transliterates "Vallander") | match | Theory of Probability **&** Its Applications 18(4), 784–786, 1974 (translation of Teor. Veroyatnost. i Primenen. 18(4) (1973), 824–827) | 10.1137/1118101 ok | MathNet.ru tvp4387 | OK; journal name with "&" |

Not reachable for metadata: dblp (bot wall, not bypassed), IEEE Xplore (empty response), epubs.siam.org and sciencedirect.com (HTTP 403). None was needed to settle a field.

## 2. Clause table

| # | clause | key | verdict | evidence (paraphrase + locator) |
|---|---|---|---|---|
| a1 | expected optimal number of bins per item tends to a constant c(mu) | rheetalagrand | SUPPORTED (abstract) | Abstract of Part II (Crossref, publisher-deposited): mu on [0,1], X_i i.i.d. mu, Q_n = minimum number of unit bins; c(mu) is defined there as lim E(Q_n)/n. |
| a2 | rate sqrt((log n)/n), K universal | rheetalagrand | SUPPORTED (abstract); it is Part II | Same abstract states that the paper proves `|E(Q_n(X_1,...,X_n))/n − c(mu)| <= K((log n)/n)^{1/2}` with K a universal constant and c(mu) depending on mu. Part I (W. T. Rhee alone, Math. Oper. Res. 13(1) (1988) 140–151, doi 10.1287/moor.13.1.140) characterises the mu with lim Q_n/n = E(X_1) a.s.; Part III (SIAM J. Comput. 18(3) (1989) 473–486, doi 10.1137/0218033) proves convergence in distribution of (Q_n − n c(mu))/sqrt n. Neither states the rate. Body of Part II NOT ACCESSIBLE (SIAM 403), so the theorem number is not given here. |
| a3 | C16: "the bound has the order of the rate of Rhee and Talagrand for bin packing with random item sizes" | rheetalagrand | SUPPORTED | (5/2) M sqrt(n log_2 n) over n marks is of order sqrt((log n)/n) per mark, the order in a2. Note for the author: theirs is a bound on an expectation over i.i.d. samples, the manuscript's is deterministic. |
| b | configuration LP in the sense of Gilmore and Gomory (patterns as columns, demand constraints) | gilmoregomory | SUPPORTED (body read) | p. 850: a variable is assigned to each "activity" (one way of cutting one stock length); constraints `a_i1 x_1 + ... + a_in x_n >= N_i`, i = 1..m, where a_ij is the number of pieces of length l_i produced by activity j; minimise `c_1 x_1 + ... + c_n x_n`. p. 849: new columns are created by an auxiliary knapsack problem. The words "configuration" and "pattern" do not occur; "in the sense of" covers that. |
| c1 | grouped item sizes of [delavegalueker] | delavegalueker | NOT ACCESSIBLE in the source; corroborated | Springer abstract only states the result (for every eps an O(n)-time algorithm S with S(L)/L* <= 1+eps for L* large); it does not mention grouping. Body paywalled. Secondary: Rothvoss, arXiv:1301.4010v3, Introduction and §5.1, says de la Vega and Lueker introduced an item-grouping technique that reduces the number of item types (groups of k items, sizes rounded up to the largest in the group). |
| c2 | grouped item sizes of [karmarkarkarp] | karmarkarkarp | NOT ACCESSIBLE in the source; corroborated | IEEE abstract (via OpenAlex) has a bound in terms of m(I), the number of distinct piece sizes, but does not describe grouping. Secondary: Rothvoss, ibid., Introduction (the algorithm first groups the items so that few distinct sizes remain) and proof text citing "the grouping procedure from [KK82]". |
| c3 | fractional solutions of configuration programs are rounded in bin packing | karmarkarkarp | PARTLY SUPPORTED by the abstract; rounding step NOT ACCESSIBLE in the source; corroborated | Abstract: the algorithms use a subroutine solving a certain LP relaxation of bin packing, the relaxation credited to Gilmore and Gomory, with O(log n) calls to it. The rounding itself is in the body. Secondary: Rothvoss, ibid., Introduction: Karmarkar and Karp gave an iterative rounding approach for that LP formulation. Caution on C16: the sentence can be read as saying that Karmarkar–Karp round "along a dyadic hierarchy"; what the secondary source describes is iterative rounding with regrouping in about log n rounds. |
| d1 | tour limits ... use random point samples | steele1981 | SUPPORTED (abstract) | Abstract (Crossref): a limit theorem for subadditive Euclidean functionals; examples include the length of the shortest path through a random sample, a rectilinear Steiner tree and a minimal matching; also a uniform convergence theorem needed in Karp's probabilistic TSP algorithm. |
| d2 | same | yukich | SUPPORTED (publisher description) | Springer "About this book": laws of large numbers, large deviations and rates of convergence for the random versions of classic Euclidean optimization problems, the traveling salesman problem named first. Chapter 4: asymptotics for Euclidean functionals, the uniform case. Body not read. |
| e1 | unequal disks into a smallest container, benchmark in global optimization | addis | SUPPORTED in substance (preprint read: Optimization Online 1343, 13 March 2006, same authors, longer title; published abstract NOT ACCESSIBLE, ScienceDirect 403) | Preprint §1: N disks of radii 1, 2, ..., N in a circle of minimal radius, formulated as min R under non-overlap and containment constraints; §1, p. 3 calls it an "extremely challenging global optimization test problem" (Addis, Locatelli, Schoen, preprint). Abstract: placing N non-overlapping circles in a smallest container is well known and widely studied. "Standard benchmark" is the manuscript's own phrase; the source says "test problem" and "widely studied". |
| e2 | same | castillo | PARTLY SUPPORTED (abstract via RePEc; body NOT ACCESSIBLE) | Abstract: a general circle packing is an optimised arrangement of N arbitrary-sized circles inside a container (rectangle or circle) without overlap; several such problems, applications, exact and heuristic strategies, numerical results with generic global optimization software; stresses the relevance of global optimization. The abstract does not say "smallest container" and does not call the problem a benchmark. |
| f | Fekete's subadditive lemma [fekete] | fekete | NOT SUPPORTED as a statement in the paper; the argument is there in a special case | GDZ scan, pp. 228, 232, 233, 234 read as images; pp. 228–249 searched in the GDZ OCR text. The paper has no general lemma about a sequence with a_{m+n} <= a_m + a_n. §2, Satz II, p. 233: for a bounded closed infinite set E with Chebyshev polynomials t_n and m_n = max_E |t_n|, the numbers rho_n = m_n^{1/n} converge to a finite limit. The proof sets alpha = lim inf, beta = lim sup, picks n with rho_n < alpha + eps, bounds `m_{nk+l} < K (alpha+eps)^{nk+l}` for 1 <= l <= n−1 through the polynomial t_n(x)^k x^l, and concludes beta <= alpha. That is the division-with-remainder argument of the lemma, in multiplicative form, for one concrete sequence. The limit is not identified with an infimum. Satz I (§1, pp. 230–232) is a monotonicity statement for the diameters d_n, not subadditivity. Residual uncertainty: pp. 229–231 and 235–249 were checked by OCR keyword search only (Hilfssatz, Folge, lim inf/sup, Grenzwert); the only Hilfssätze found are IV and V, on V_n and m_n. |
| g | the integral of the quantile difference is the Kantorovich distance between the laws on the line | vallender | SUPPORTED (Russian original read in full on p. 824–825; English translation NOT ACCESSIBLE) | MathNet abstract and the paper's English summary (p. 827): the Wasserstein distance between probability distributions on the line coincides with the L^1 distance between their distribution functions. Theorem, p. 824: `R(P,Q) = ∫_{−∞}^{∞} |F(x) − G(x)| dx`, where R(P,Q) = inf E rho(xi, eta) over couplings (eq. (1)) and F, G are the distribution functions; valid whether the quantities are finite or not, and inf can be replaced by min. Proof, p. 825: with xi = F^{-1}(zeta), eta = G^{-1}(zeta), zeta uniform on [0,1], `E|xi − eta| = ∫_0^1 |F^{-1}(y) − G^{-1}(y)| dy = ∫ |F(x) − G(x)| dx`. So the quantile form used in the manuscript is in the paper itself. The paper says "Wasserstein distance"; "Kantorovich distance" is the manuscript's name for the same quantity (inf of E|xi − eta|). |

## 2a. Replacement wording for the clauses that are not supported as written

(f) C5, `sections/words.tex`:
```latex
the subadditive lemma that goes back to Fekete~\cite[proof of Satz~II]{fekete}; see~\cite[Theorem~4.9]{walters}, applied to the span plus one.
```
A shorter form that is also safe: `Fekete's subadditive lemma~\cite[Theorem~4.9]{walters} (the argument is in~\cite[\S 2]{fekete})`. The usual `Fekete's lemma~\cite{fekete}` is common practice in the literature, but the cited paper does not contain the statement.

(e) C4, `main.tex`:
```latex
Packing unequal disks into a container is a widely studied test problem of global
optimization~\cite{addis,castillo}.
```
If "smallest container" must stay, cite it to `addis` alone, which treats radii $1,\dots,N$ in a circle of minimal radius: `...into a smallest container is a widely studied test problem of global optimization~\cite{addis}; see also~\cite{castillo}.`

(c) C4 and C16: no change of wording is required by what was found, but the primary texts of `delavegalueker` and `karmarkarkarp` were not readable. Either read the two papers before submission, or keep the citations and accept that the attribution rests on the abstract of Karmarkar–Karp plus a secondary source. For C16, a wording that does not suggest a dyadic scheme in Karmarkar–Karp:
```latex
The proof rounds a fractional selection of blocks of an optimal placement along a
dyadic hierarchy; rounding fractional solutions of a configuration program is the
approach of Karmarkar and Karp to bin packing~\cite{karmarkarkarp}.
```

(g) C6: supported. Optional precision, since the cited theorem is stated for distribution functions and names the distance after Wasserstein: `The integral is the Kantorovich (Wasserstein) distance between the laws of the square roots of the marks~\cite{vallender}.`

## 3. Corrected BibTeX (only entries where something changes)

```bibtex
@article{delavegalueker,
  author = {{Fernandez de la Vega}, W. and Lueker, G. S.},
  title = {Bin packing can be solved within $1+\varepsilon$ in linear time},
  journal = {Combinatorica},
  volume = {1}, number = {4}, year = {1981}, pages = {349--355},
  doi = {10.1007/BF02579456}
}
```
Reason: with `W. Fernandez de la Vega`, BibTeX takes "de la" as a von-part and "Vega" as the surname, so the entry is sorted (and, in some styles, abbreviated) under "de la Vega". Crossref and Springer give the family name as "Fernandez de la Vega".

```bibtex
@article{fekete,
  author = {M. Fekete},
  title = {{\"U}ber die {V}erteilung der {W}urzeln bei gewissen algebraischen {G}leichungen mit ganzzahligen {K}oeffizienten},
  journal = {Mathematische Zeitschrift},
  volume = {17}, number = {1}, year = {1923}, pages = {228--249},
  doi = {10.1007/BF01504345}
}
```
Reason: issue 1 confirmed by Crossref and Springer; volume and pages were already right.

```bibtex
@book{yukich,
  author = {J. E. Yukich},
  title = {Probability Theory of Classical {E}uclidean Optimization Problems},
  series = {Lecture Notes in Mathematics},
  volume = {1675},
  publisher = {Springer-Verlag}, address = {Berlin},
  year = {1998},
  doi = {10.1007/BFb0093472}
}
```
Reason: volume 1675 confirmed on the Springer book page.

```bibtex
@article{vallender,
  author = {S. S. Vallender},
  title = {Calculation of the {W}asserstein distance between probability distributions on the line},
  journal = {Theory of Probability \& Its Applications},
  volume = {18}, number = {4}, year = {1974}, pages = {784--786},
  doi = {10.1137/1118101}
}
```
Reason: SIAM/Crossref journal title uses "&". Author spelling "Vallender" is the one on the SIAM translation and in Crossref; keep it.

```bibtex
@inproceedings{karmarkarkarp,
  author = {N. Karmarkar and R. M. Karp},
  title = {An efficient approximation scheme for the one-dimensional bin-packing problem},
  booktitle = {23rd Annual Symposium on Foundations of Computer Science (SFCS 1982)},
  publisher = {IEEE}, address = {Chicago, IL}, year = {1982}, pages = {312--320},
  doi = {10.1109/SFCS.1982.61}
}
```
Reason: unchanged except the optional conference place from the Crossref event record. The booktitle is the Crossref/IEEE one.

Unchanged and correct as in B5: `gilmoregomory`, `rheetalagrand`, `steele1981`, `addis`, `castillo`.

## 4. What could not be accessed

- Body of Rhee–Talagrand Part II (epubs.siam.org, 403): rate taken from the publisher-deposited abstract; theorem number unknown.
- Body of Fernandez de la Vega–Lueker (Springer paywall) and of Karmarkar–Karp (IEEE Xplore empty response; no open copy found).
- Published abstracts and bodies of Addis et al. and Castillo et al. on ScienceDirect (403). Addis: 2006 preprint read instead. Castillo: abstract via RePEc only.
- English translation of Vallender (SIAM paywall): the Russian original and its English summary were read.
- Body of Yukich and of Steele 1981 (not needed; abstract and publisher description suffice for the clause).
- dblp (bot wall) and Project Euclid (empty page to the fetcher).
- Fekete 1923: full scan available; four pages read as images, the other eighteen by OCR search.

## 5. Sources fetched

- Crossref: `https://api.crossref.org/works/<doi>` for the ten DOIs, plus 10.1287/moor.13.1.140 and 10.1137/0218033
- OpenAlex: `https://api.openalex.org/works/doi:10.1109/SFCS.1982.61` (IEEE abstract) and five others
- Springer: `https://link.springer.com/book/10.1007/BFb0093472`, `https://link.springer.com/article/10.1007/BF02579456`, `https://link.springer.com/article/10.1007/BF01504345`
- EuDML: `https://eudml.org/doc/167739`; GDZ: volume PPN266833020_0017, images 233, 237, 238, 239 and OCR text of images 233–254
- MathNet: `https://www.mathnet.ru/eng/tvp4387` and its full-text PDF
- Optimization Online: `https://optimization-online.org/wp-content/uploads/2006/03/1343.pdf`
- RePEc: `https://ideas.repec.org/a/eee/ejores/v191y2008i3p786-802.html`
- Gilmore–Gomory full text: `https://www.cs.uleth.ca/~benkoczi/OR/read/cutting-stock-LP.pdf` (course-hosted JSTOR copy)
- Secondary: Rothvoss, `https://arxiv.org/pdf/1301.4010` (v3)
