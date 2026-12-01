# P1 — new references (E33) and citing sentences (E11, E14, E21): source check

Checked 2026-12-01. Read-only. Input: `editor/EDITOR_P1.md`, edits E11, E14, E21, E33.
Every verdict below rests on something fetched today; where the primary text was closed, that is stated.

## 0. What was fetched, and what was not accessible

| Source | Fetched | Not accessible |
|---|---|---|
| Crossref API | all 11 DOIs + book DOI 10.1007/978-3-319-59250-3 | — |
| Springer pages | wang-gounaris, fischer-symmetry (full text, open access), cafieri-messine, grosso, cook-exact, vipr chapter, IPCO 2017 book page | bodies of wang-gounaris, cafieri-messine, grosso, cook-exact, vipr (paywalled; abstract + reference list only) |
| Stack Exchange API | question 4619480 | (the HTML page answers 403 to scripted fetch; API used) |
| packomania.com | home page, `ccin/ccin.html` | — |
| Optimization Online | Addis–Locatelli–Schoen preprint PDF (2006/03/1343), Grosso et al. preprint PDF (2008/06/1999), VIPR = ZIB Report 16-58 PDF (2016/11/5740), Wang–Gounaris record 2019/12/7531 (abstract only, no PDF) | — |
| CMU KiltHub | A. Wang, PhD thesis (doi 10.1184/R1/13050224.v1), Chapter 7 = the Wang–Gounaris paper (same abstract, same 75/54 counts) | the published JOGO body itself |
| Wiley Online Library | Hifi–M'Hallah full text (open access) | — |
| RePEc/EconPapers | Castillo–Kampas–Pintér abstract | Castillo body (ScienceDirect: 403, then a captcha page; not attempted) |
| ACM DL | Bellman record + first-page image (p. 61); Held–Karp 1961 ACM national meeting version (abstract) | — |
| SIAM epubs | — | Held–Karp 1962 page: 403 / bot check, not attempted. Metadata from Crossref and zbMATH (Zbl 0106.14103) only |
| ScienceDirect | — | Addis (published abstract), Castillo: 403 |
| HAL | Cafieri–Messine record hal-05387156 (notice, no file) | full text |

Side effects to know about: the ACM PDF link for Bellman made the browser pane show a save dialog (nothing was saved by me; link not retried), and on dl.acm.org I chose "Use necessary cookies only". Four PDFs sit in `bibcheck/dl_*` (three preprints, one thesis).

## 1. Metadata (E33), field by field

"OK" = identical to the fetched record. Issue numbers are given because Crossref has them; E33 omits `number` consistently, which is a style choice, not an error.

| Key | Authors | Title | Journal / book | Vol (issue) | Pages | Year | DOI | Verdict |
|---|---|---|---|---|---|---|---|---|
| mse-question | OK: owner display name "Dan" (user 398708) | OK (API title has `...`; `\ldots` is fine) | Mathematics Stack Exchange, q. 4619480 | — | — | created 2023-01-16 11:46 UTC: OK | — | OK. Note: question last edited 2026-08-05; title as of today is the one in E33 |
| packomania | E. Specht on site; "Eckard Specht" on `ccin.html` meta: OK | OK | site | — | — | page footer dated 01-Dec-2026: OK | — | URL: `http://www.packomania.com` answers 301 to `https://www.packomania.com/`. Use https (corrected entry below) |
| wang-gounaris | OK | OK | J. Glob. Optim.: OK | 80 (2) | 357–385 OK | print June 2021, online 4 Jan 2021: OK | OK | OK |
| fischer-symmetry | OK | OK | J. Glob. Optim.: OK | none on Crossref, none on Springer ("J Glob Optim (2026)") | none (Springer meta shows a provisional 1–18) | online 12 Jan 2026: OK | OK | OK. Still online-first today; recheck at submission stands. Open access (CC BY) |
| cafieri-messine | OK | OK | J. Glob. Optim.: OK | 93 (3) | 733–745 OK | print Nov 2025, online 28 Oct 2025: OK | OK | OK |
| grosso | OK (initials only in the record) | OK | J. Glob. Optim.: OK | 47 (1) | 63–81 OK | print May 2010 (online 9 Jul 2009): OK | OK | OK |
| addis | OK | OK | Oper. Res. Lett.: OK | 36 (1) | 37–42 OK | Jan 2008: OK | OK | OK |
| castillo | OK | OK | Eur. J. Oper. Res.: OK | 191 (3) | 786–802 OK | Dec 2008: OK | OK | OK |
| hifi | OK | OK | Adv. Oper. Res.: OK | 2009 (Wiley meta: issue 1; Crossref: none) | Crossref `page` = 1–22; article ID 150624 (Wiley first page = 150624) | 2009 (online 5 Jul 2009): OK | OK | OK as written (article ID in `pages`). Publisher is now Wiley (was Hindawi); irrelevant for the entry |
| held-karp | OK | OK | J. Soc. Indust. Appl. Math.: OK | 10 (1) | 196–210 OK | March 1962: OK | OK | OK |
| bellman | OK | OK | J. ACM: OK | 9 (1) | 61–63 OK | Jan 1962: OK | OK | OK |
| cook-exact | OK | OK | Math. Program. Comput.: OK | 5 (3) | 305–344 OK | print Sep 2013, online 30 Jun 2013: OK | OK | OK. (The VIPR chapter's own reference list prints "3, 305–344"; Crossref and Springer say 5.) |
| vipr | OK | OK | booktitle OK but incomplete | LNCS **10328** (missing in E33) | 148–160 OK | 2017 OK | OK | Add editors and LNCS volume (corrected entry below). Publisher "Springer", address "Cham": confirmed (Crossref: Springer International Publishing, Cham) |

`vipr` confirmed details: book "Integer Programming and Combinatorial Optimization", subtitle "19th International Conference, IPCO 2017, Waterloo, ON, Canada, June 26–28, 2017, Proceedings"; editors Friedrich Eisenbrand and Jochen Koenemann; Lecture Notes in Computer Science, volume 10328; Springer, Cham; chapter first online 24 May 2017.

## 2. Corrected entries (only those that change)

```bibtex
@misc{packomania,
  author       = {Eckard Specht},
  title        = {{Packomania}},
  howpublished = {\url{https://www.packomania.com/}. Accessed 1 December 2026},
  year         = {2026}
}
% For the r_i = i family specifically, the page is
% https://www.packomania.com/ccin/ccin.html (last update shown: 10-Sep-2026).

@incollection{vipr,
  author    = {Kevin K. H. Cheung and Ambros Gleixner and Daniel E. Steffy},
  title     = {{Verifying Integer Programming Results}},
  editor    = {Friedrich Eisenbrand and Jochen Koenemann},
  booktitle = {Integer Programming and Combinatorial Optimization},
  series    = {Lecture Notes in Computer Science},
  volume    = {10328},
  publisher = {Springer},
  address   = {Cham},
  pages     = {148--160},
  year      = {2017},
  doi       = {10.1007/978-3-319-59250-3_13}
}
```

Unchanged and verified: `mse-question`, `wang-gounaris`, `fischer-symmetry` (no volume/pages yet), `cafieri-messine`, `grosso`, `addis`, `castillo`, `hifi`, `held-karp`, `bellman`, `cook-exact`.
Optional `number` fields if the style wants them: wang-gounaris 2, cafieri-messine 3, grosso 1, addis 1, castillo 3, held-karp 1, bellman 1, cook-exact 3.

## 3. Clauses

Evidence is given as short key phrases with location; "thesis ch. 7" = Wang's CMU thesis chapter reproducing the Wang–Gounaris paper; "preprint" = Optimization Online version.

| # | Clause | Entry | Verdict | Evidence (location) |
|---|---|---|---|---|
| a | non-overlap conditions are reverse convex in the center coordinates | wang-gounaris | SUPPORTED | Abstract: non-overlapping constraints are "a form of reverse convex constraints". Thesis ch. 7, (7.1)/(7.20): the constraint is written in the centre coordinates (a_i, b_i) |
| b | radii r_i = i are a standard benchmark family for packing unequal circles into a smallest containing circle | addis | SUPPORTED (preprint) | Preprint §1: disks of radius "1, 2, . . . , N inside a circle whose radius is minimal"; the whole paper is about this contest problem (recmath.org Circle Packing contest); acknowledgements thank Al Zimmermann as organizer; called a "global optimization test problem" (§1). Published abstract not accessible |
| b | same | grosso | SUPPORTED, narrowly (preprint) | Preprint §1: contest instances with radii "1, 2, . . . , n inside a circular container"; Table 4 test n.8 is n = 15 with r_1 = 1, r_{i+1} = r_i + 1. Only this one instance has radii i; the paper's main subject is equal circles and literature instances with other radii. It names the "Circle Packing Contest" (recmath.org URL), not Al Zimmermann. Published abstract confirms only circular container with minimum radius |
| b | same | packomania | SUPPORTED | Home page section "Circles in a circle (r_i = i)"; `ccin.html` heading: unequal circles with integer radii in a circle, "a.k.a. Al Zimmermann's Programming Contests – Circle Packing" |
| c | In global optimization, circle packing is a standard nonconvex test class | castillo | NOT SUPPORTED as written (abstract only; body not accessible) | Abstract supports the link to global optimization ("relevance of global optimization in solving circle packing problems") but says nothing about a "standard test class" |
| c | same | hifi | NOT SUPPORTED as written (full text read) | §1: variants "formulated as nonconvex optimization problems"; §2: "continuous global optimization". No statement that circle packing is a standard test class; the words "test problem/instance" do not occur |
| d | heuristic searches [addis, grosso, packomania] | addis, grosso | SUPPORTED | Addis preprint abstract: local and global optimization mixed with random search and local moves, "putative optimal solutions". Grosso abstract: Monotonic Basin Hopping and Population Basin Hopping |
| d | same | packomania | NOT SUPPORTED as written | It is a table of best known packings (proven optima in bold), not a search method |
| d | exact branch-and-bound methods based on relaxations and symmetry breaking, for a smallest containing circle | wang-gounaris | Container: SUPPORTED. Branch-and-bound with relaxations: SUPPORTED. "exact": NOT SUPPORTED as written | Thesis §7.5.1.1: two settings, (i) a larger circle of minimal radius R and (ii) a sheet of fixed width, minimal length ("packing circles into a rectangle"). Circle instances are r_i = i^p, N = 5..11, p ∈ {1, 1/2, −1/2, −2/3, −1/5}, taken from packomania. Abstract: a "branch-and-bound code", "54 provably optimal solutions". Thesis §7.5: LP relaxations via CPLEX, absolute optimality tolerance 1e-4, i.e. floating-point spatial branch-and-bound; the source says "guaranteed optimality", never "exact". It also adds symmetry-breaking constraints (§7.5.1.2) |
| d | same | fischer-symmetry | Minimal outer circle + symmetry-breaking constraints: SUPPORTED. "exact branch-and-bound method": NOT SUPPORTED as written | Abstract: circle "of minimal radius centered at the origin"; constraints proved to remove rotations and certain reflections. §1: the paper deliberately does not develop an algorithm; models are passed to "the global solver BARON" (via NEOS). §4.1: BARON stops at relative gap 1e-9·R_low or absolute 1e-6, 2-hour limit; several instances end with an open gap. §4.1 also states that PUC instances are "frequently based on" r_i := i (usable for clause b) |
| e | Interval branch-and-bound gives computer-assisted proofs … for a covering problem | cafieri-messine | Covering problem, computer-assisted proof, interval computation: SUPPORTED (abstract). "branch-and-bound": NOT ACCESSIBLE | Abstract: covering a rectangle with six identical circles; "exact global optimization relying on interval-based computation"; "numerical proof of a theoretical result". The abstract does not say branch-and-bound; body paywalled, HAL has no file. Reference list cites Messine's interval global-optimization papers |
| f | a Held–Karp dynamic program (recurrence over (subset, endpoint) states of paths) | bellman | SUPPORTED | p. 61, eq. (1): f(i; j_1,…,j_k) = "length of a path of minimum length from i to 0" through the k remaining cities, i.e. state = (endpoint, set). Same page: results of this nature "independently obtained by M. Held and R. M. Karp" |
| f | same | held-karp | SUPPORTED by proxy; the 1962 SIAM text itself NOT ACCESSIBLE | SIAM page closed to me. The 1961 ACM national-meeting paper with the same title and authors (doi 10.1145/800029.808532) has an abstract: dynamic programming for the traveling-salesman problem through "a simple recursion scheme". Bellman p. 61 attributes the same results to Held and Karp. Whether the 1962 recurrence is written in the forward (subset, last city) form the manuscript calls "forward" could not be read |
| g | exact rational mixed-integer programming | cook-exact | SUPPORTED | Title; abstract: "an exact rational solver for mixed-integer linear programming" |
| g | verifiable branch-and-bound certificates | vipr | SUPPORTED | Abstract: "independently verifiable certificates of claimed results". ZIB Report 16-58 §4 "Branch-and-cut certificates": the branch-and-bound tree is flattened into a list of checkable statements |

## 4. Replacement wording for what is not supported as written

**c** (E14, first sentence). Replace
`In global optimization, circle packing is a standard nonconvex test class~\cite{castillo,hifi}.`
with
`Circle packing problems are nonconvex and are widely studied in global optimization~\cite{castillo,hifi}.`
(Castillo abstract; Hifi §1–§2.) If "test problem" must stay, the source that says it is `addis` (preprint §1), and only for the radii 1..N instance.

**d** (E14, second sentence). Replace
`heuristic searches~\cite{addis,grosso,packomania} coexist with exact branch-and-bound methods based on relaxations and symmetry breaking~\cite{wang-gounaris,fischer-symmetry}.`
with
`heuristic searches~\cite{addis,grosso} and tables of best-known packings~\cite{packomania} coexist with spatial branch-and-bound methods that prove optimality within a numerical tolerance, using tailored relaxations~\cite{wang-gounaris} and symmetry-breaking constraints~\cite{fischer-symmetry}.`
Reasons: neither source calls its method exact, both work in floating point with stated tolerances, and the next sentences of E14 use "exact" for integer/rational arithmetic, so the contrast would be blurred; Fischer et al. contribute constraints and run BARON, they do not propose a branch-and-bound method; packomania is a results table.

**e** (E14, third sentence), only if the body cannot be checked by the author: replace `Interval branch-and-bound gives` with `Interval-based global optimization gives`. The abstract supports the second, not explicitly the first. (The `markot05`, `markot21` half of that sentence was outside this check.)

**b** (E11) is supported for all three. Two optional refinements the sources allow:
- `fischer-symmetry` (§4.1) and `wang-gounaris` (thesis §7.5.1.3) also use r_i = i instances and could be added to the citation; Fischer et al. say such instances are "frequently" used, which is the closest any source comes to "standard".
- Grosso et al. carry this family as one instance (n = 15) plus a pointer to the contest; if a referee objects, `addis` and `packomania` alone carry the clause.

**a, f, g**: no change needed. For **f**, the author should open the SIAM paper once (DOI resolves; the page was closed to scripted access) to confirm the form of the recurrence before calling the manuscript's program "forward Held–Karp".
