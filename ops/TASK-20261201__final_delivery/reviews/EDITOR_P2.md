# EDITOR_P2 — SIDMA desk triage and submission kit

Manuscript: "The minimum central circle for prescribed radius profiles" (M. Falconi), folder `wt/p2/paper_assets/journal_p2_sidma/`, read at commit `b999f9f` plus the untracked `sections/rate.tex`. Report only: no repository file was edited. All web facts were read on **2026-12-01** unless another date is given.

## 0. Verdict

**Overall desk-reject risk: HIGH as the draft stands, MEDIUM after the fixes below and with the rate theorem in the main text.**

The mathematics is not what puts it at risk. Three things do:

1. **Positioning (highest weight).** 13 references, 3 of them the author's own unrefereed items (two arXiv preprints, one GitHub Markdown note). The paper never names its nearest neighbours in discrete optimization: the configuration LP of bin packing, the Rhee–Talagrand limit `c(mu)` with rate `K((log n)/n)^(1/2)`, Fekete's lemma (cited through an ergodic-theory textbook). SIAM's May 2026 note lists "insufficient or inappropriate references" and papers that "fail to clarify their mathematical contributions" among the marks of a substandard submission (A6).
2. **Status of arXiv:2609.13630.** The first-page footnote calls it "an earlier version", the introduction calls it "the earlier uniform-profile paper [6]" that "proved" the uniform case. An editor reads the second as prior publication of part of the results. SIDMA's policy has a specific rule for that (A2).
3. **Editor-facing hygiene.** Three data links point at a tag that does not exist on GitHub; the AI statement names no tool (and the source still carries the reminder comment); the supplement abstract and bibliography contain internal project language ("Ringmin", "scientific snapshot", "does not ... assert external scientific acceptance"); two headline bounds of the abstract are proved only in the supplement.

**25 proposed edits** (Part C): 13 touch nothing pinned; 12 touch something pinned by `tests/test_journal_p2_sidma.py` (8 pinned text or link counts, 4 only because they add bibliography keys).

Statement and section numbers in this report are those of the compiled `main.pdf` without the rate section (10 pages). With the rate section after Section 4, "Section 5", "Proposition 6.1" and "Section 7.1" each move up by one.

Limits of this report, stated once: `epubs.siam.org` served a bot check (HTTP 403) on every page after the first two, to both fetch tools. I did not work around it. Facts that depend on those pages are marked **[not read today]** with the source I used instead.

---

## Part A — What the journal's pages say

### A1. Journal home
- URL: https://www.siam.org/publications/siam-journals/siam-journal-on-discrete-mathematics/
- "SIDMA publishes research articles on a broad range of topics from pure and applied mathematics including combinatorics and graph theory, discrete optimization and operations research, theoretical computer science, and coding and communication theory."
- Latest items shown: Volume 40, Issue 3 (July–August 2026). Links: Submit an Article -> `https://sidma.siam.org/cgi-bin/main.plex`; Contact -> https://www.siam.org/publications/siam-journals/contact-siam-journals-staff/ ; help address printed on the submission site: `sidma@siam.org`.

### A2. Editorial policy (scope)
- URL: https://epubs.siam.org/journal/sidma/editorial-policy (read in full before the bot check started).
- "publishes research papers of exceptional quality in pure and applied discrete mathematics, broadly interpreted. The journal's focus is primarily theoretical rather than empirical ... Submissions must be clearly written and make a significant contribution."
- Listed topics include "combinatorial optimization, including approximation algorithms", "discrete and computational geometry", "design and analysis of algorithms for discrete structures", "probabilistic methods and randomized algorithms".
- Prior publication rule, verbatim: "If the results contained in a SIDMA submission have been previously published in any form, authors must clearly indicate this both in their cover letter and in a footnote on the first page of the manuscript and also provide an overview of the revisions in the cover letter. In addition, authors must upload the previously published work along with their submission to SIDMA."
  - The page does not say whether an arXiv preprint counts as "published in any form". Safe reading: treat arXiv:2609.13630v3 that way (footnote, cover letter with overview of changes, upload the v3 PDF). It costs nothing and removes concern 2 above.
- No page limit and no anonymization rule on this page.

### A3. Editorial board
- URL: https://epubs.siam.org/journal/sidma/editorial-board
- **Editor-in-Chief: Maya Stein, University of Chile.**
- Associate Editors (as printed): Kristóf Bérczi (Eötvös Loránd), Marthe Bonamy (Bordeaux, LaBRI), Karthekeyan Chandrasekaran (UIUC), David Conlon (Caltech), Christine Heitsch (Georgia Tech), Gwenaël Joret (ULB), Jaehoon Kim (KAIST), Yusuke Kobayashi (Kyoto), Daniel Král (Leipzig), Shoham Letzter (UCL), Anita Liebenau (UNSW), Jie Ma (USTC), Piotr Micek (Jagiellonian), Natasha Morrison (Victoria), Jon Noel (Victoria), Isabella Novik (Washington), Will Perkins (Georgia Tech), Michał Pilipczuk (Warsaw), Heiko Röglin (Bonn), Ron M. Roth (Technion), Pascal Schweitzer (Kaiserslautern), Jean-Sébastien Sereni (CNRS), Ilya Shkredov (Steklov), Sebastian Siebertz (Bremen), Sophie Spirkl (Waterloo), Andrew H. Suk (UC San Diego), Martin Tancer (Charles University), László Végh (Bonn), David R. Wood (Monash), Yutaro Yamaguchi (Osaka), Josephine Yu (Georgia Tech), Stanislav Živný (Oxford).
- The page prints no subject areas per editor. Who handles discrete geometry / packing / combinatorial optimization is therefore my reading, not a fact from the page: discrete geometry — Suk, Tancer; combinatorial optimization and LP — Végh, Bérczi, Chandrasekaran, Kobayashi, Yamaguchi, Röglin. Only Röglin's own page was fetched (D5).

### A4. Author instructions on the submission site
- URL: https://sidma.siam.org/cgi-bin/main.plex?form_type=display_auth_instructions
- Review process: author submits; "The Editor-in-Chief assigns an Associate Editor to act as Reviewing Editor"; the AE selects referees; "The Associate Editor makes a decision and the author is contacted."
- To gather before submitting: for all authors first and last names, postal addresses, work telephone numbers, e-mail addresses; title and running title; abstract; "Manuscript file in PDF format" with figures embedded inline; "Contact information (e-mail address and institution) of suggested editors and/or peer reviewers, if any".
- After upload: review the files, then click "Approve Files" (pending items carry a red arrow). Status: log in, "Live Manuscripts", "Check Status".
- Resubmission, verbatim: "A resubmission of a manuscript previously rejected by this journal will generally not be considered for publication. If the author seeks an exception to this policy, or if the manuscript was previously rejected by another SIAM journal, the history of the manuscript will be available to the handling editor and possibly to referees."
  - **The Journal of Computational Geometry is not a SIAM journal. Nothing I read requires disclosing that rejection, and the cover letter in D1 does not mention it.**
- References: alphabetical or citation order; journal titles abbreviated as in Mathematical Reviews. Illustrations: professional quality, "lines one point or thicker", readable in black and white.
- "Original Scholarship": large duplication "of another author's or one's own work is a sign of poor scholarship".

### A5. General SIAM author page
- Live URL https://epubs.siam.org/journal-authors **[not read today]**. Read instead: Internet Archive copy of **2025-10-02**, https://web.archive.org/web/20251002045155/https://epubs.siam.org/journal-authors . Re-read the live page before submitting.
- "Submit your paper and a cover letter in PDF format via the Journal Submission & Tracking System. Figures, if any, must be embedded 'inline'."
- "Authors can suggest an editor from among those listed on the journal's masthead, but the editor-in-chief has the exclusive right to assign papers".
- "To assist referees unpublished references can also be submitted with an indication of whether they have been accepted for publication." (applies to [6] and [7]).
- Desk rejection: editors "have the mandate to reject (without review) papers that, in their opinion, are not suitable for publication in the journal due to subject matter or clear weaknesses in scientific content or presentation style."
- Abstract: "A one-paragraph abstract not exceeding 250 words ... mathematical formulas and bibliographic references should be kept to a minimum".
- "Keywords and MSC codes must accompany all articles."
- Abbreviated title: at most 50 characters, no abbreviations ("Minimum central circles" complies).
- Page limits are listed for SIAP, SICON, SIMAX, SINUM, SISC, SIMODS (20), MMS, SIAGA, SIOPT, JUQ (25), SIMA (35). **SIDMA is not in the list: no page limit stated.**
- Macros: "Authors are highly encouraged to prepare their papers using SIAM's LaTeX 2e macros ... doing so is optional". The 2025-10-02 copy lists `siamart250211.cls`.
- Crossref Similarity Check runs on every submission (the overlap with the author's own arXiv v3 and its ancillary S1 will show; explain it in the cover letter).
- Open access is optional (APC $3,500); a Consent to Publish form is completed by the corresponding author at submission.
- Timing: average submission-to-acceptance about ten and a half months; referees asked for two months.
- Journal-specific page https://epubs.siam.org/journal/sidma/instructions-for-authors **[not read today]**.

### A6. AI / large language models
- Policy page https://epubs.siam.org/artificial-intelligence, headed "Version 2.0 — Effective May 2026" **[not read today]**. What I have is the search engine's summary of that page, not its text: authors must be human and able to defend every part of the submission; every co-author is accountable; AI use is reported in the Acknowledgments or a Declarations section; consequences include rejection, limits on future submissions, notice to institutions, correction or retraction. **Read the page yourself and match its wording before finalizing the statement.**
- Read in full: T. G. Kolda (SIAM Vice President for Publications), "A Contract of Trust: Artificial Intelligence Usage for SIAM Journal Submissions", SIAM News, 2026-05-01, https://www.siam.org/publications/siam-news/articles/a-contract-of-trust-artificial-intelligence-usage-for-siam-journal-submissions/
  - "SIAM authors (all of whom must be human) may use AI tools, provided that they properly disclose their usage per the SIAM Publications AI Policy."
  - Fabricated references: "the consequences will include banning the authors from submitting to SIAM publications for a minimum of one year."
  - "Substandard submissions" are described as "papers that fail to clarify their mathematical contributions, are very far outside the journal scope, have limited mathematical substance, have pages of equations without context, contain incoherent or incorrect arguments, or have insufficient or inappropriate references."
  - "SIAM editors and referees may reject an article for poor scholarship, even if there is no specific technical error."
  - Referees are currently prohibited from using AI tools.
- Consequence for this paper: every reference must be checkable (done for all 12 DOIs in `references.bib` and all proposed additions, B5), and the statement should name the tools (C12).

### A7. Required statements
- Funding: the SIAM class puts it in the title footnote, `\thanks{Submitted to the editors DATE. \funding{...}}` (source: `ex_article.tex` and `docsiamart.tex` inside the bundled `siamart_251216.zip`, a local file). The draft has neither.
- Conflicts of interest, data/code availability: no SIDMA rule found on the pages I could read. A reproducibility badge for SIDMA: none found; whether one exists could not be checked today.

### A8. Manuscript format
- Class in use: `siamart251216` (header: "December 2025"). The 2025-10-02 archive copy of SIAM's page lists `siamart250211`, so 251216 is a later release; a search hit shows it in a 2026 arXiv build log. **Whether a newer class has been posted since December 2025 could not be confirmed today.**
- `review` option (class documentation): "Recommended for submitting your manuscript to a SIAM journal. Adds line numbers as well as the statement 'This manuscript is for review purposes only'". The draft uses it. `hidelinks`, `supplement`, `onefignum`, `onetabnum` are declared options of the class.
- Review type: the author page asks for names and has no anonymization step; SIAM's page speaks of "protecting reviewer anonymity". Single-anonymous by all evidence; I found no sentence stating it.
- Preprints: no statement found on the pages read beyond A2.

### A9. Supplementary materials
- URL: https://sidma.siam.org/html/sidma_ejp_tips.htm
- Purpose: "additional figures or examples, animations, data sets used in the paper, computer code ... or other materials that are necessary to fully document the research".
- "Supplementary Materials under consideration for SIDMA will be refereed." Referees or editor "may suggest changes, including removing some extraneous Supplementary Materials or moving items from the main text to the Supplementary Materials."
- Must be submitted with the first submission. Several files: use TAR/TGZ/RAR/ZIP.
- "An index of Supplementary Materials must also be submitted. Each item should be listed along with a brief description and a **justification for why the item should be included**." Templates: `https://epubs.siam.org/pb-assets/files/SMindex.html` and `.txt` **[not read today]**.
- Numbering "S1, S2, etc." recommended for supplementary figures and tables.
- Allowed types: TIF, JPG, GIF, PS, EPS, PSD, PDF, PPT, PPS, AU, MP3, WAV, MPG, MP4, AVI, MOV, TXT, TEX; code inside TAR/TGZ/RAR/ZIP.
- "If a ... ZIP file is included ..., it is recommended that a corresponding TXT file also be included within that gives an index of the contents."
- Code "should be a snapshot of the code used to obtain the published results"; later versions via a link to a public repository.
- "there is currently no size restriction", virtual machines excepted. Nothing requires a supplement to be self-contained.

### A10. Submission system
- https://sidma.siam.org/cgi-bin/main.plex — EJPress version 5.0. Login by site account or ORCID; "New users: Register here". The form fields beyond A4 are behind the login and were not inspected (no account was created).

### A11. Recent SIDMA papers nearest to this one
Found through Crossref (ISSN 1095-7146) by title; abstracts not read. Pages give the length.

| DOI | Authors, title | Vol(issue), pages, year | Length |
|---|---|---|---|
| 10.1137/22m1490314 | Prymak, A New Bound for Hadwiger's Covering Problem in E³ | 37(1), 17–24, 2023 | 8 |
| 10.1137/22m1514155 | Fu, Xue, Zong, Lower Bounds on Lattice Covering Densities of Simplices | 37(3), 1788–1804, 2023 | 17 |
| 10.1137/20m1324831 | Musin, Majorization and Minimal Energy on Spheres | 35(3), 1578–1591, 2021 | 14 |
| 10.1137/24m1640859 | Deza, Onn, Pokutta, Pournin, Kissing Polytopes | 38(4), 2643–2664, 2024 | 22 |
| 10.1137/21m1403163 | Lim, McCann, On the Cardinality of Sets in R^d Obeying a Slightly Obtuse Angle Bound | 36(2), 1093–1101, 2022 | 9 |
| 10.1137/21m1457199 | Bougeret, Dósa, Goldberg, Poss, Constant-Ratio Approximation for Robust Bin Packing with Budgeted Uncertainty | 36(4), 2534–2552, 2022 | 19 |
| 10.1137/17m1122529 | Jansen, Klein, A Robust AFPTAS for Online Bin Packing with Polynomial Migration | 33(4), 2062–2091, 2019 | 30 |
| 10.1137/20m1319395 | Däubel, An Improved Upper Bound for the Ring Loading Problem | 36(2), 867–887, 2022 | 21 |
| 10.1137/22m149819x | Kunisky, The Discrepancy of Unsatisfiable Matrices and a Lower Bound for the Komlós Conjecture Constant | 37(2), 586–603, 2023 | 18 |
| 10.1137/18m1169473 | Lidický, Pfender, Semidefinite Programming and Ramsey Numbers | 35(4), 2328–2344, 2021 | 17 |

Reading: SIDMA does publish bounds on geometric constants, computer-assisted bounds and bin-packing LP papers, in 8 to 30 pages. I found no SIDMA paper on unequal disks around a circle or on the limit constant of a continuous placement problem. The fit is defensible, not obvious; the paper has to show its discrete-optimization face on page 1.

---

## Part B — Desk-reject risk by item

| Item | Risk | Reason |
|---|---|---|
| Scope fit | MEDIUM | The discrete content is real (optimal ordering, LP on words with rational-vertex recovery, quantile types, dyadic rounding in the rate proof) but the first page reads as analysis: weak convergence, empirical laws, `E(mu)`. Nothing ties it to combinatorial optimization vocabulary. |
| Title | MEDIUM | "Radius profiles" is the author's own term and "minimum central circle" does not say packing or ordering. No editor keyword in it. See VOICE NOTES. |
| Abstract | MEDIUM | 165 words (limit 250), one paragraph, main theorem in sentence 3: fine. Against it: 13 formulas, three decimals of 10–12 digits, and undefined terms ("marks", "words", "quantile types", "Coupled terminal subsets"). SIAM asks for formulas "kept to a minimum". |
| First page | MEDIUM-HIGH | Footnote and introduction disagree on what arXiv:2609.13630v3 is. No "Submitted to the editors" line, no funding line. "Paper I" is used before it is introduced. |
| Related work | HIGH | See B5. |
| Length and structure | MEDIUM | 10 pages (about 12.5 with the rate section) plus a 15-page supplement. Short for SIDMA but within the observed range. The weak point is that Proposition 6.1 has only a "Proof outline" that cannot be followed without the supplement, and the square-radius lower bound of the abstract is proved only there. |
| Keywords, MSC | LOW-MEDIUM | See B6. |
| Use of the supplement | MEDIUM-HIGH | Permitted (A9) and refereed, but it carries two abstract-level results and internal project language. The upper-bound certificates and the LP example are on GitHub only, not in the supplementary files. |
| Professional finish | HIGH until fixed | See B7. |

### B5. What an editor expects to see cited

Missing and directly relevant. All entries below were checked against Crossref today (title, authors, venue, pages, year, DOI); raw output in `editor/p2_web/crossref_refs.txt`.

1. **Configuration LP.** Program (4.1) is a configuration LP: words are patterns, balance constraints are demands. Gilmore–Gomory 1961; rounding of types: Fernandez de la Vega–Lueker 1981, Karmarkar–Karp 1982.
2. **A limit that depends only on the law, with a universal rate.** Rhee–Talagrand 1989: for bin packing with i.i.d. sizes of law `mu`, `|E(Q_n)/n - c(mu)| <= K((log n)/n)^(1/2)` with `K` universal (Crossref abstract). Same shape as Theorem `thm:rate`. Citing it is the single most useful positioning move for the new section.
3. **Subadditivity.** Fekete 1923. The draft cites Walters, *An Introduction to Ergodic Theory*, Theorem 4.9, which is correct but reads oddly here.
4. **Subadditive Euclidean functionals.** Steele 1981 (the paper), Yukich 1998 (the monograph), beside the cited BHH and Steele's book.
5. **Unequal disks as an optimization benchmark.** Addis–Locatelli–Schoen 2008; Castillo–Kampas–Pintér 2008.
6. **Transport distance on the line.** The stability bound after Theorem 3.2 is `2 sqrt(M)` times the Kantorovich distance between the laws of the square roots. Vallender 1974 (a SIAM journal).

Optional: Kenyon–Rémila 2000 (strip packing by configuration LP), Hoberg–Rothvoss 2017 (additive gap for bin packing), Bobkov–Ledoux 2019 (one-dimensional transport rates; relevant if a rate for `W_n` is ever stated).

Monge / product-matrix TSP is already covered by Supnick and Burkard et al.

```bibtex
@article{gilmoregomory,
  author = {P. C. Gilmore and R. E. Gomory},
  title = {A linear programming approach to the cutting-stock problem},
  journal = {Operations Research},
  volume = {9}, number = {6}, year = {1961}, pages = {849--859},
  doi = {10.1287/opre.9.6.849}
}
@article{delavegalueker,
  author = {W. Fernandez de la Vega and G. S. Lueker},
  title = {Bin packing can be solved within $1+\varepsilon$ in linear time},
  journal = {Combinatorica},
  volume = {1}, number = {4}, year = {1981}, pages = {349--355},
  doi = {10.1007/BF02579456}
}
@inproceedings{karmarkarkarp,
  author = {N. Karmarkar and R. M. Karp},
  title = {An efficient approximation scheme for the one-dimensional bin-packing problem},
  booktitle = {23rd Annual Symposium on Foundations of Computer Science (SFCS 1982)},
  publisher = {IEEE}, year = {1982}, pages = {312--320},
  doi = {10.1109/SFCS.1982.61}
}
@article{rheetalagrand,
  author = {W. T. Rhee and M. Talagrand},
  title = {Optimal bin packing with items of random sizes {II}},
  journal = {SIAM Journal on Computing},
  volume = {18}, number = {1}, year = {1989}, pages = {139--151},
  doi = {10.1137/0218009}
}
@article{fekete,
  author = {M. Fekete},
  title = {{\"U}ber die {V}erteilung der {W}urzeln bei gewissen algebraischen {G}leichungen mit ganzzahligen {K}oeffizienten},
  journal = {Mathematische Zeitschrift},
  volume = {17}, year = {1923}, pages = {228--249},
  doi = {10.1007/BF01504345}
}
@article{steele1981,
  author = {J. M. Steele},
  title = {Subadditive {E}uclidean functionals and nonlinear growth in geometric probability},
  journal = {The Annals of Probability},
  volume = {9}, number = {3}, year = {1981}, pages = {365--376},
  doi = {10.1214/aop/1176994411}
}
@book{yukich,
  author = {J. E. Yukich},
  title = {Probability Theory of Classical {E}uclidean Optimization Problems},
  series = {Lecture Notes in Mathematics},
  publisher = {Springer}, year = {1998},
  doi = {10.1007/BFb0093472}
}
@article{addis,
  author = {B. Addis and M. Locatelli and F. Schoen},
  title = {Efficiently packing unequal disks in a circle},
  journal = {Operations Research Letters},
  volume = {36}, number = {1}, year = {2008}, pages = {37--42},
  doi = {10.1016/j.orl.2007.03.001}
}
@article{castillo,
  author = {I. Castillo and F. J. Kampas and J. D. Pint{\'e}r},
  title = {Solving circle packing problems by global optimization: Numerical results and industrial applications},
  journal = {European Journal of Operational Research},
  volume = {191}, number = {3}, year = {2008}, pages = {786--802},
  doi = {10.1016/j.ejor.2007.01.054}
}
@article{vallender,
  author = {S. S. Vallender},
  title = {Calculation of the {W}asserstein distance between probability distributions on the line},
  journal = {Theory of Probability and Its Applications},
  volume = {18}, number = {4}, year = {1974}, pages = {784--786},
  doi = {10.1137/1118101}
}
% optional
@article{kenyonremila,
  author = {C. Kenyon and E. R{\'e}mila},
  title = {A near-optimal solution to a two-dimensional cutting stock problem},
  journal = {Mathematics of Operations Research},
  volume = {25}, number = {4}, year = {2000}, pages = {645--656},
  doi = {10.1287/moor.25.4.645.12118}
}
@inproceedings{hobergrothvoss,
  author = {R. Hoberg and T. Rothvoss},
  title = {A logarithmic additive integrality gap for bin packing},
  booktitle = {Proceedings of the Twenty-Eighth Annual ACM-SIAM Symposium on Discrete Algorithms},
  publisher = {SIAM}, year = {2017}, pages = {2616--2625},
  doi = {10.1137/1.9781611974782.172}
}
@article{bobkovledoux,
  author = {S. Bobkov and M. Ledoux},
  title = {One-dimensional empirical measures, order statistics, and {K}antorovich transport distances},
  journal = {Memoirs of the American Mathematical Society},
  volume = {261}, number = {1259}, year = {2019},
  doi = {10.1090/memo/1259}
}
```
Caveats. Yukich: the series volume number (1675, from memory) is not in the Crossref record, so it is left out. Addis et al. and Castillo et al.: titles and metadata verified, abstracts not readable today; the sentence proposed in C4 claims only what the titles support. Read both abstracts before citing. What I state about Fernandez de la Vega–Lueker and Karmarkar–Karp (grouping of item sizes, rounding of the configuration LP) is textbook knowledge, not something read today.

Existing bibliography: all 12 DOIs resolve (11 in Crossref; the JoCG DOI resolves at doi.org to jocg.org article 3056). One defect: Supnick has no page range (C7).

### B6. Keywords and MSC 2020
Codes checked in the zbMATH Open classification API today (`editor/p2_web/msc_zbmath.txt`):

| Code | Official text | Use |
|---|---|---|
| 52C15 | Packing and covering in 2 dimensions (aspects of discrete geometry) | primary |
| 05B40 | Combinatorial aspects of packing and covering | add |
| 90C27 | Combinatorial optimization | add |
| 90C05 | Linear programming | keep |
| 65G30 | Interval and finite arithmetic | optional, for the certified bounds |
| 52C26 | Circle packings and discrete conformal geometry | **misleading**: this is the Koebe–Andreev–Thurston subject, not this paper |
| 60F99 | None of the above, but in this section (limit theorems in probability) | do not use: the paper has no probability |
| 52A40 | Inequalities and extremum problems involving convexity | not needed |

Best set: **52C15, 05B40, 90C27, 90C05** (plus 65G30 if wanted). The arXiv listing uses 52C15, 52C26, 90C05 and a test pins that string (C14).

Keywords: see C13.

### B7. Unprofessional or unresolved items
1. **Dead links.** `git ls-remote --tags origin` shows no tag `paper-ii-sidma-r1` (tags present: `final`, `v0.1-submission`, `v0.2`, `v1.0-arxiv-v1`, `v1.1.0-dcg-presubmission`). The three links in "Data and code availability" return nothing until the tag is pushed. The test file says the tag "will be created on the merged commit": make it a gate before the PDF is uploaded.
2. **AI statement.** Names no tool; the source carries `% author: add Claude (Anthropic) to this statement`. Under A6 the disclosure is the author's contract with the journal. "Adversarial checks" is house jargon.
3. **Reference [5]** is a Markdown file in a GitHub repository, described as "Ringmin-squared, commit 1d0a5de". The repository is public and its `main` is that commit (checked with `git ls-remote`), but the entry does not say "unpublished note". Since the supplement now proves the lower bound, [5] is only an attribution.
4. **Supplement.** Abstract: "asymptotic central-circle constant of Ringmin" and "does not revise that manuscript or assert external scientific acceptance". Section 1: "The Ringmin problem". Section SM12: "immutable scientific snapshot" with a bare commit hash, "the older finite-paper v2 source is not used as the target", "no checkout history or old task dossier is required". Bibliography: five uncited `\nocite` items, four of them repository paths with no URL, and the fifth titled "Ringmin asymptotic sequel", which is not the title of arXiv:2609.13630.
5. **"S1" / "S2" / "L1–L8"** in the main text. The class numbers the supplement "SM"; "S1" and "S2" are names from the arXiv ancillary files. "L1–L8" is undefined in the article. "S1 of [6]" sends the reader to the preprint for bounds that are in this submission's own supplement.
6. **SMindex.html** has descriptions but no justification per item (A9); `s1_support.zip` has `README.md` and `MANIFEST.json` but no TXT index, and ships a `.gitattributes`.
7. Title footnote lacks "Submitted to the editors DATE" and `\funding`.
8. Supnick: pages missing.
9. Email and affiliation: "Independent researcher, Parma, Italy" with a Gmail address is acceptable SIAM format; nothing to change. An ORCID linked to the SIAM account is worth having (A5).
10. Figures: both are vector PDFs embedded inline. Line weights (1 pt minimum) not measured.

### B8. The earlier referee report: what is still open
| Report point | Now |
|---|---|
| Major 1, advance over shelf packing and over v3 | Shelf paragraph added: closed. Relation to v3: **open** (footnote and introduction disagree, C1–C2). No hardness statement, as the paper now says. |
| Major 2, square-radius comparator | Closed (Section 5, Theorem SM13.1, abstract). Residue: the comparator is a GitHub note (C8). |
| Major 3, force and cost of the LP | Closed in form (Section 4.2, primal/dual pair, Table 1, input-access remarks). **Open in substance:** the tightest computed bracket, `[5/(81 pi), 32/(81 pi)]`, is weaker than the paper's own elementary bounds, as the text admits. |
| Major 4, law theorem first | Closed (Sections 2–3 general, uniform case as corollaries, two sampling examples). |
| Major 5, three kinds of error | Closed (Section 7.1). The rate theorem now makes one of its sentences wrong (C17). |
| Minor: proceedings citation | Closed. |
| Minor: "within 1/(2n)" | Closed in the supplement. |
| Minor: `E` in S1 versus `E(mu)` | Closed (proof outline). |
| Minor: provenance and freedom of the three cutoffs and two line orders | Line orders: one sentence added ("Search produced the two line orders"). Cutoffs: **open** (VOICE NOTES). |
| Decision 3, finite-size rate | Supplied by Theorem `thm:rate` for quantile templates. |

---

## Part C — Fixes that need no new mathematics

Line numbers are those of commit `b999f9f` and will shift; locate by the snippet. "Pinned" means a test in `tests/test_journal_p2_sidma.py` fails if the edit is applied without changing the test.

Two test facts that cut across several edits:
- `test_submission_metadata_and_bibliographies` requires the keys of `references.bib` and `supplement-references.bib` to equal the reviewed `\bibitem` keys plus `squared`. **Any added or removed bibliography entry is pinned** (C4, C5, C6, C16, C24).
- `test_law_and_specializations_are_included` requires the `\input{sections/...}` lines of `main.tex` to be exactly `law`, `words`. Adding `\input{sections/rate}` is pinned.

**The files changed while this report was being written.** The OLD texts below are those of commit `b999f9f`. The uncommitted working tree (main.tex, both `.bib` files, the test file, `sections/rate.tex`) already overtakes some edits. Checked at the end of this pass:

| Edit | State in the working tree |
|---|---|
| C7 | Done (pages 179–201 added). |
| C8 | Bib entry reworded differently ("Research note in *Power-Ringmin: Quadratic Radii*, repository ..."). It still does not say "unpublished" and adds one more project name. The main-text half ("Ringmin-squared project") is still open. |
| C17 | Done in a shorter form ("Theorem `thm:rate` bounds the passage ... by `(5/2) M sqrt(log_2 n / n)`"). Nothing false remains; my version also gives the lower side and the `W_n` term. |
| C18 | Done in other words ("the true order of the subleading term"). |
| C20 | Done in other words (a fourth repository link, "rate check"). |
| C24 | (b) done. (a) solved another way: the four notes now carry URLs at commit `3beb8d7`, which exists on `origin/main` with all four files (checked locally). They remain uncited `\nocite` items. (c) still open. |
| C15, C16 | Not yet applied: abstract and introduction do not mention the rate. |
| all others | Open; their OLD snippets were each found exactly once in the current files. |

Three remarks on the in-progress changes. The data section now begins "All files named below are in the repository ... at tag `paper-ii-sidma-r1`": the tag still does not exist (R8). The new reference `arb` (Johansson, IEEE Trans. Comput. 66(8) (2017) 1281–1292, doi 10.1109/TC.2017.2690633) checks out in Crossref. The Walters entry lost its DOI; `10.1007/978-1-4612-5775-2` was confirmed in Crossref today for that book and can stay.

### C1. Title footnote — `shared.tex` l. 6–7 — not pinned
Snippet: `\thanks{An earlier version appeared as`
OLD
```latex
\title{The minimum central circle for prescribed radius profiles\thanks{An earlier version appeared as
\href{https://arxiv.org/abs/2609.13630v3}{arXiv:2609.13630v3}.}}
```
NEW
```latex
\title{The minimum central circle for prescribed radius profiles\thanks{Submitted to the editors DATE.
An earlier version, restricted to consecutive integer radii, appeared as
\href{https://arxiv.org/abs/2609.13630v3}{arXiv:2609.13630v3}.
\funding{The author received no funding for this work.}}}
```
Why: SIAM's template footnote; SIDMA's first-page rule (A2); says what the earlier version covered. Confirm the funding sentence is true.

### C2. Status of [6] in the introduction — `main.tex` l. 60–62 — not pinned
Snippet: `the earlier uniform-profile paper~\cite{supp}`
OLD
```latex
For radii $1,\ldots,n$, the earlier uniform-profile paper~\cite{supp}
proved quadratic growth
```
NEW
```latex
For radii $1,\ldots,n$, the preprint version of this article~\cite{supp}
proved quadratic growth
```
Why: one story with the footnote; removes the reading "already published elsewhere".

### C3. "Paper I" before its introduction — `main.tex` l. 73–74 — not pinned
Snippet: `version of Paper~I~\cite{paperI}. The upper witness`
OLD
```latex
version of Paper~I~\cite{paperI}. The upper witness
```
NEW
```latex
version of the companion paper~\cite{paperI}, called Paper~I below. The upper witness
```
Why: the name is defined only 25 lines later.

### C4. Positioning in "Related problems" — `main.tex` l. 106–107 — text not pinned, new bib keys pinned
Snippet: `The tour limits of~\cite{bhh,steele} use random point samples.`
OLD
```latex
in the present problem. The tour limits of~\cite{bhh,steele} use random point samples. Here
each size may have its own deterministic set of marks. Our numerical
```
NEW
```latex
in the present problem. The tour limits of~\cite{bhh,steele1981,steele,yukich} use random point samples. Here
each size may have its own deterministic set of marks. The closest
combinatorial analogue is bin packing with item sizes drawn from a law
$\mu$, where the expected optimal number of bins per item tends to a
constant $c(\mu)$~\cite{rheetalagrand}. The program~\eqref{eq:lp} is a
configuration linear program in the sense of Gilmore and
Gomory~\cite{gilmoregomory}, with words in place of bin patterns and
quantile types in place of the grouped item sizes
of~\cite{delavegalueker,karmarkarkarp}. Packing unequal disks into a
smallest container is a standard benchmark in global
optimization~\cite{addis,castillo}. Our numerical
```
Why: B5 items 1, 2, 4, 5. This is new prose in your name: rewrite freely, keep the citations.

### C5. Fekete's lemma — `sections/words.tex` l. 33–34 — text not pinned, new bib key pinned
Snippet: `subadditivity~\cite[Theorem~4.9]{walters} to the span plus one.`
OLD
```latex
subadditivity~\cite[Theorem~4.9]{walters} to the span plus one.
```
NEW
```latex
Fekete's subadditive lemma~\cite{fekete}, \cite[Theorem~4.9]{walters}, to the span plus one.
```
Why: the standard attribution.

### C6. Name the transport distance — `sections/law.tex` l. 162–163 — text not pinned, new bib key pinned
Snippet: `The integrand is Riemann integrable because both quantiles are bounded`
OLD
```latex
The integrand is Riemann integrable because both quantiles are bounded
and monotone. Monotonicity is needed only for the template.
```
NEW
```latex
The integrand is Riemann integrable because both quantiles are bounded
and monotone. The integral is the Kantorovich distance between the laws
of the square roots of the marks~\cite{vallender}. Monotonicity is needed only for the template.
```
Why: `sqrt(Q_mu)` is the quantile function of the root mark, and the `L^1` distance of quantile functions is the Kantorovich distance on the line. One sentence lets a reader recognize the stability bound.

### C7. Supnick page range — `references.bib`, entry `supnick` — not pinned
Snippet: `volume = {66},`
OLD
```bibtex
  volume = {66},
  year = {1957},
  doi = {10.2307/1970124}
```
NEW
```bibtex
  volume = {66},
  year = {1957},
  pages = {179--201},
  doi = {10.2307/1970124}
```
Why: incomplete reference. Crossref confirms first page 179; the last page 201 is the standard citation, from memory: check it on JSTOR.

### C8. Call [5] what it is — `references.bib` and `supplement-references.bib`, entry `squared`; `main.tex` l. 158–159 — not pinned (the full commit hash stays)
Snippet (bib): `{Ringmin-squared, commit \texttt{1d0a5de}}`
OLD
```bibtex
  howpublished = {\href{https://github.com/falker47/ringmin-squared/blob/1d0a5dea10cd09783a9c0e2d54ede79b790cce2b/research/ALL_N_LOWER_BOUND.md}{Ringmin-squared, commit \texttt{1d0a5de}}},
```
NEW
```bibtex
  howpublished = {Unpublished research note, \href{https://github.com/falker47/ringmin-squared/blob/1d0a5dea10cd09783a9c0e2d54ede79b790cce2b/research/ALL_N_LOWER_BOUND.md}{\texttt{github.com/falker47/ringmin-squared}, commit \texttt{1d0a5de}}},
```
Snippet (main): `Ringmin-squared project~\cite[bounds (22)--(23)]{squared}.`
OLD
```latex
Ringmin-squared project~\cite[bounds (22)--(23)]{squared}.
```
NEW
```latex
author's unpublished note~\cite[bounds (22)--(23)]{squared}.
```
Why: an editor should not have to click to learn that [5] is the author's own note.

### C9. Proof outline, first sentence — `main.tex` l. 206–207 — not pinned
Snippet: `gives the complete proof L1--L8 and the exact arithmetic`
OLD
```latex
Supplement S1 (Theorem~\ref{s1-thm:main}) gives the complete proof L1--L8 and the exact arithmetic
certificates for Proposition~7 of~\cite{supp}.
```
NEW
```latex
The supplement (Theorem~\ref{s1-thm:main}) gives the complete proof, in eight steps labelled L1--L8 there, and the exact arithmetic
certificates. The bound first appeared as Proposition~7 of~\cite{supp}.
```
Why: "S1" and "L1–L8" are undefined in the article; the old sentence says the certificates are for a proposition of another document.

### C10. Same paragraph — `main.tex` l. 208–209 — not pinned
Snippet: `S1's essential coupled information`
OLD
```latex
The energy denoted by $E$ in S1 is computed for one finite order. Here
$E(\mu)$ denotes the limiting mean line span. S1's essential coupled information is one shared crossing energy for the
```
NEW
```latex
The energy denoted by $E$ in the supplement is computed for one finite order. Here
$E(\mu)$ denotes the limiting mean line span. The essential coupled information there is one shared crossing energy for the
```
Why: naming only.

### C11. Point at this submission's own supplement — `main.tex` l. 228–229 — not pinned
Snippet: `limiting argument are supplied in S1 of~\cite{supp}.`
OLD
```latex
limiting argument are supplied in S1 of~\cite{supp}.
```
NEW
```latex
limiting argument are Lemma~\ref{s1-lem:floors} and Proposition~\ref{s1-prop:finite} of the supplement.
```
Why: the referee should not need the preprint. Both labels exist in `supplement.tex`. I chose them from the referee table (uniform floor estimates; finite minimax with explicit error coefficient): confirm they are the bounds you mean.

### C12. AI statement — `main.tex` l. 293–297 — **pinned** (acknowledgment text and the comment count)
Snippet: `% author: add Claude (Anthropic) to this statement`
OLD
```latex
AI assistance was used for proof exploration, software, drafting and
adversarial checks. Responsibility for the mathematical statements and
presentation rests with the author.
% author: add Claude (Anthropic) to this statement
```
NEW
```latex
AI tools (Claude, Anthropic; [LIST EVERY OTHER TOOL USED]) were used for proof exploration, software, drafting and
adversarial checks. Responsibility for the mathematical statements and
presentation rests with the author.
```
Why: SIAM requires proper disclosure (A6); the comment is an unfinished instruction in a file SIAM will receive. Fill the bracket yourself and compare with the policy page.

### C13. Keywords — `main.tex` l. 32–35 — not pinned
Snippet: `circle packing, geometric optimization, asymptotic limits`
OLD
```latex
circle packing, geometric optimization, asymptotic limits, linear programming,
rigorous computation
```
NEW
```latex
packing of unequal disks, optimal ordering, combinatorial optimization, linear programming,
limit law, convergence rate, computer-assisted bounds
```
Why: "circle packing" suggests the conformal subject; the new list carries the words an editor of discrete optimization searches for.

### C14. MSC codes — `main.tex` l. 36–38 — **pinned** in the first form, not pinned in the second
Snippet: `52C15, 52C26, 90C05`
OLD
```latex
52C15, 52C26, 90C05
```
NEW (recommended)
```latex
52C15, 05B40, 90C27, 90C05
```
NEW (keeps the pinned string and the arXiv listing)
```latex
52C15, 52C26, 90C05, 05B40, 90C27
```
Why: B6.

### C15. Abstract: the rate — `main.tex` l. 14–31 — **pinned**
Two insertions; every existing sentence stays. About 200 words after the change (limit 250).

(a) Snippet: `word costs, where $M$ is the common mark bound.`
OLD
```latex
word costs, where $M$ is the common mark bound.
For consecutive integer radii
```
NEW
```latex
word costs, where $M$ is the common mark bound.
For the quantile sample of $\mu$ the minimum span of $n$ points differs
from $nE(\mu)$ by at least $-M$ and at most $\frac52M\sqrt{n\log_2 n}$,
uniformly in $\mu$.
For consecutive integer radii
```
(b) Snippet: `profile theorem also applies to every fixed positive power of the labels.`
OLD
```latex
profile theorem also applies to every fixed positive power of the labels.
```
NEW
```latex
profile theorem also applies to every fixed positive power $p$ of the labels,
with error term $O(n^{p+1/2}\sqrt{\log n})$.
```
Why: the rate is now a main result and must be in the abstract.

### C16. Introduction: the rate — `main.tex` after l. 68 — text not pinned; `karmarkarkarp`, `rheetalagrand` are new bib keys (pinned)
Snippet: `counts, at a cost of at most $M$ per join.`
OLD
```latex
counts, at a cost of at most $M$ per join.
```
NEW
```latex
counts, at a cost of at most $M$ per join.

For the quantile sample of a law the limit comes with a rate that does
not depend on the law. By Theorem~\ref{thm:rate} the minimum span of the
$n$ marks $Q_\mu(i/n)$ differs from $nE(\mu)$ by at least $-M$ and at most
$\frac52M\sqrt{n\log_2 n}$. Hence
$R_p^*(n)=C_pn^{p+1}+O(n^{p+1/2}\sqrt{\log n})$ for outer radii $i^p$,
and in particular $\Rstar(n)=\CC n^2+O(n^{3/2}\sqrt{\log n})$. The proof
rounds a fractional selection of blocks of an optimal placement along a
dyadic hierarchy, as fractional solutions of configuration programs are
rounded in bin packing~\cite{karmarkarkarp}. The bound has the order of
the rate of Rhee and Talagrand for bin packing with random item
sizes~\cite{rheetalagrand}.
```
Why: states the theorem where the editor looks for it and gives the comparison a discrete-optimization reader will make anyway. `R_p^*` and `C_p` are used here before Corollary 4.4 defines them; the introduction already does that for `R_2^*(n)` and `C_2`.

### C17. "Three sources of error" — `main.tex` l. 251–252 — not pinned
Snippet: `Even for the quantile grid, the passage from its`
OLD
```latex
arbitrarily slowly. Even for the quantile grid, the passage from its
finite mean span to $E(\mu)$ uses the limit in Lemma~\ref{lem:profile-copy}.
```
NEW
```latex
arbitrarily slowly. For the quantile grid itself the passage from its
finite mean span to $E(\mu)$ is quantitative. By Theorem~\ref{thm:rate}
it costs between $-M/n$ and $\frac52M\sqrt{\log_2 n/n}$, uniformly in the
law. For an arbitrary list Corollary~\ref{cor:rate-ring} adds
$2\sqrt M\,W_n$, where $W_n$ is the mean matched distance of the square
roots, so a rate for a specified family follows from a rate for $W_n$.
```
Why: the old sentence says the template term has only a limit. That is now false.

### C18. Open questions — `main.tex` l. 268–270 — not pinned
Snippet: `the structure of optimizing orders and subleading`
OLD
```latex
linear programs, the structure of optimizing orders and subleading
terms remain open.
```
NEW
```latex
linear programs, the structure of optimizing orders and the true order
of the error term remain open. Theorem~\ref{thm:rate} bounds
$b_n^Q-nE(\mu)$ above by $\frac52M\sqrt{n\log_2 n}$, and we do not know
whether it is bounded.
```
Why: "subleading terms remain open" is no longer accurate without qualification.

### C19. Data availability: lead with the submitted file — `main.tex` l. 275–278 — not pinned (link kept)
Snippet: `{frozen archive}`
OLD
```latex
Supplement S1 gives the proof and exact verifier for
Proposition~\ref{prop:lower}. In the
\href{https://github.com/falker47/ringmin/raw/paper-ii-sidma-r1/paper_assets/paper_ii_journal/source_bundle.zip}{frozen archive}
run \texttt{python -I -S verify.py} from \texttt{lower\_supplement/}.
```
NEW
```latex
The supplement gives the proof and exact verifier for
Proposition~\ref{prop:lower}. In the supplementary file
\texttt{s1\_support.zip}, also contained in the
\href{https://github.com/falker47/ringmin/raw/paper-ii-sidma-r1/paper_assets/paper_ii_journal/source_bundle.zip}{frozen archive},
run \texttt{python -I -S verify.py} from \texttt{lower\_supplement/}.
```
Why: SIAM wants the code snapshot in the supplementary materials (A9); the referee already has the zip.

### C20. Data availability: the finite check of the rate proof — `main.tex` l. 290–291 — **pinned** (the test expects exactly three repository links)
Snippet: `are replayed by \texttt{check\_example.py}.`
OLD
```latex
for Table~\ref{tab:worked-lp-example} are replayed by \texttt{check\_example.py}.
```
NEW
```latex
for Table~\ref{tab:worked-lp-example} are replayed by \texttt{check\_example.py}.
The finite check for $2\le n<2^{11}$ in the proof of Theorem~\ref{thm:rate} is
\href{https://github.com/falker47/ringmin/tree/paper-ii-sidma-r1/independent_check/p2_rate}{\texttt{check.py}}.
```
Why: the proof says the range "was evaluated in exact integer arithmetic"; a computer-assisted step needs its script named. `independent_check/p2_rate/check.py` exists in the checkout (untracked today).

### C21. Supplement abstract — `supplement.tex` l. 22–23 and 33–34 — **pinned**
(a) Snippet: `asymptotic central-circle constant of`
OLD
```latex
$C_*\ge\Cterm+\etaw$ for the asymptotic central-circle constant of
Ringmin. Three nested
```
NEW
```latex
$C_*\ge\Cterm+\etaw$ for the asymptotic central-circle constant of
consecutive integer radii. Three nested
```
(b) Snippet: `not revise that manuscript or assert external scientific acceptance.`
OLD
```latex
This supplement reconstructs Proposition 7 of arXiv:2609.13630 and does
not revise that manuscript or assert external scientific acceptance.
```
NEW
```latex
The bound first appeared as Proposition 7 of the preprint arXiv:2609.13630.
```
Why: project name and a disclaimer addressed to nobody a referee knows.

### C22. Supplement Section 1 — `supplement.tex` l. 40 — **pinned**
Snippet: `The Ringmin problem places circles`
OLD
```latex
The Ringmin problem places circles of radii $1,\ldots,n$ externally
```
NEW
```latex
The problem places circles of radii $1,\ldots,n$ externally
```
Why: project name.

### C23. Supplement "Verification scope and provenance" — `supplement.tex` l. 846–856 — **pinned**
Snippet: `The analytic provenance is the immutable scientific snapshot`
OLD: from `The analytic provenance is the immutable scientific snapshot` through `no checkout history or old task dossier is required.` (11 lines).
NEW
```latex
The companion \href{s1_support.zip}{\texttt{s1\_support.zip}} contains the
arithmetic scripts, \texttt{certificate.json}, a dependency map
\path{DEPENDENCIES.md} recording hypotheses and verification limits, a
\texttt{MANIFEST.json} of SHA-256 hashes, and \texttt{VERIFICATION.md},
which reports only checks actually run.
```
Why: a bare commit hash, "finite-paper v2", "task dossier" mean nothing outside the repository.

### C24. Supplement bibliography — `supplement.tex` l. 103–104 and 860, `supplement-references.bib` — **pinned**
(a) Snippet: `\nocite{paper,terminal,stability,crossing,limit}`
OLD
```latex
\nocite{paper,terminal,stability,crossing,limit}
```
NEW
```latex
\nocite{paper}
```
and delete the entries `terminal`, `stability`, `crossing`, `limit`.
(b) Snippet: `title = {Ringmin asymptotic sequel},`
OLD
```bibtex
  title = {Ringmin asymptotic sequel},
  howpublished = {\href{https://arxiv.org/abs/2609.13630}{arXiv:2609.13630}, Proposition 7}
```
NEW
```bibtex
  title = {Minimum central circles: An effective characterization of the global asymptotic constant},
  howpublished = {\href{https://arxiv.org/abs/2609.13630v3}{arXiv:2609.13630v3}, Proposition 7},
  year = {2026}
```
(c) Snippet: `The references identify provenance; no external proof or operational log is`
OLD
```latex
The references identify provenance; no external proof or operational log is
needed to follow the arguments below.
```
NEW
```latex
No external proof is
needed to follow the arguments below.
```
Why: four references are file paths with no location a referee can open; the fifth has a title that is not the preprint's (the arXiv title was read today).

### C25. `SMindex.html` — not pinned
Add one justification sentence per item, as A9 requires, and list the certificate package if it is added (R6):
- after the `supplement.pdf` contents: `<p>Justification: the article states the explicit lower bound for consecutive integer radii with a proof outline and cites the square-radius lower bound; this file contains both complete proofs and is needed to referee them.</p>`
- after the `s1_support.zip` contents: `<p>Justification: the enclosure of the lower bound rests on exact rational arithmetic; the archive is the snapshot of the code and certificate that produced it.</p>`
Also add inside the zip a plain `INDEX.txt` listing its 13 files (recommended in A9). Compare with SIAM's template, which I could not open today.

### VOICE NOTES (yours to rewrite; I would not change them for you)
1. **Title.** "The minimum central circle for prescribed radius profiles". It says neither packing nor ordering nor limit. The decision is yours; a title naming disks, the limit law and the linear program would do more work on an editor's list.
2. **Abstract**, "0.1405694688<C_\ast<0.140958576058" and "C_2<0.088581212993". Ten to twelve digits in an abstract read as numerics. Outward rounding to five places is exact and safe (`0.14056 < C_* < 0.14096`, `C_2 < 0.08859`). Pinned.
3. **Abstract**, "Coupled terminal subsets give the lower bound". Undefined outside the supplement. Pinned.
4. **Introduction**, "Search produced the two line orders." True and too short: an editor wants to hear "heuristic search; the certificate is independent of it" in one breath.
5. **Section 6**, the three cutoffs "(2091/10000, 10907/50000, 23/100)" appear with no word on where they come from or that other admissible choices also give valid bounds (referee's last minor point, still open).
6. **Proof outline of Proposition 6.1**, from "An explicit assignment dual bounds the reflected-grid energy" to "Uniform finite errors vanish at every fixed strictly separated width vector." Six sentences of supplement vocabulary; nobody can check them from the article. Consider three plain sentences on the mechanism.
7. **Section 4.1**, "Even the sole type at $k=1$ for $\delta_c$ requires access to the atom location $c$." Correct, cryptic.
8. **Section 4.2**, "At $k=r=16$, even one byte per word would require $2^{64}$ bytes for full enumeration in memory." It concedes that the LP is not usable as stated; say what a reader should do instead or leave it to the table.
9. **Section 7**, last sentence, "Bounds on the limiting coefficient alone place no contact requirements on an individual finite optimizer." Hard to parse cold.
10. **Acknowledgment**, "adversarial checks". House term.
11. **Proof of Theorem 4.1**, "In the uniform case these type limits were obtained in [6] by applying subadditivity ... to the span plus one." A historical aside inside a proof; it could go.
12. **Supplement title block**, "Proposition 6.1 of the article concerns the integer radii." Reads as a correction slip.
13. **Remark 5.2**, an arXiv version number in running text ("appear in arXiv:2609.13630v3 and its supplement S2").
14. **`sections/rate.tex`**, first sentence, "carries no rate, and none is possible for arbitrary arrays": the example that proves it is in Section 7.1; a pointer would help.

### RECORDED, NOT APPLIED (needs new mathematics, computation or packaging)
- R1. An LP instance whose bracket beats the elementary bounds (larger `k`, `r` by column generation, or a law with a closed form). The present example demonstrates correctness, not usefulness.
- R2. Sharpness of the rate: a lower bound on `b_n^Q - nE(mu)`, or boundedness. The remark in the rate section says this is unknown.
- R3. A corollary for i.i.d. random marks (almost-sure limit and rate through `W_n`). It would connect to Rhee–Talagrand in one line and make the paper look at home in SIDMA; it is new mathematics.
- R4. Any complexity statement for approximating `E(mu)`.
- R5. Narrowing either bracket (`C_*` width about 3.9e-4, `C_2` about 4.0e-4).
- R6. Packaging: put the two line certificates, `verify_line_certificate.py`, the LP example checker and the rate check into the supplementary zip with a new manifest. Today the two upper bounds of the abstract are verifiable only from GitHub.
- R7. Structure: move the proof of Theorem SM13.1 (one and a half pages, induced cycles and edge splitting) into Section 5. No new mathematics, but it rewrites the pinned supplement body and the pinned section list. It would put the most combinatorial proof of the paper where the editor sees it.
- R8. Create and push the tag `paper-ii-sidma-r1` (B7 item 1). Tag creation is outside the standing authorization in `AGENTS.md`; it needs your explicit go-ahead.

### The rate theorem: placement and sentences
- Placement (decided): a new section input after `sections/words`. `R_p^*(n)`, `C_p` and `cor:profile-powers` are defined in Section 4.3, so nothing is referenced forward. In the supplement it would hide the paper's most combinatorial proof and add to the B-table's weakest row.
- Exact sentences: abstract C15, introduction C16, "Three sources of error" C17, open questions C18, data availability C20.
- Sentences it makes false or stale:
  1. `main.tex`, Section 7.1: "Even for the quantile grid, the passage from its finite mean span to $E(\mu)$ uses the limit in Lemma 3.1." **False in what it implies.** Fixed by C17.
  2. `main.tex`, Section 7: "... and subleading terms remain open." **Stale.** Fixed by C18.
  3. `main.tex`, abstract: "The profile theorem also applies to every fixed positive power of the labels." True, undersells. C15(b).
  4. `sections/law.tex`, Corollary 3.3, `\Rstar(n)=\CC n^2+o(n^2)`, and `sections/words.tex`, Corollary 4.4, `R_p^*(n)=C_p n^{p+1}+o(n^{p+1})`. Still true; superseded by Corollary `cor:rate-ring`. No edit needed.
  5. Stays true: "Weak convergence makes this term vanish but prescribes no rate in $n$" (arbitrary arrays; the `epsilon_n` example).
- Side effects: `\input{sections/rate}` and a fourth repository link each break a test (above). In the rate section, Lemma `lem:rate-types` repeats a step of the proof of Theorem 4.1 (delete `q` zeros, append `q` top marks); once the section follows `words`, it can cite that step or the theorem's proof can cite the lemma.

---

## Part D — Submission kit

### D1. Cover letter (PDF, addressed to the Editor-in-Chief)
Every statement about the paper is taken from the manuscript. Brackets are for you to fill.

> [Place, date]
>
> Professor Maya Stein
> Editor-in-Chief, SIAM Journal on Discrete Mathematics
>
> Dear Professor Stein,
>
> I submit the manuscript "The minimum central circle for prescribed radius profiles" for publication in SIDMA as a research article.
>
> The problem is an ordering problem for disks. Given n disks, place them around a central circle, each tangent to it, with disjoint interiors, and minimize the central radius. The radii are N_n a_{n,i} with marks a_{n,i} in a fixed interval [0, M]. The main results are:
>
> 1. A limit law (Theorem 3.2). If the empirical distributions of the marks converge weakly to mu, then R_n/(N_n n) tends to E(mu)/pi, where E(mu) is the limiting mean span of points on a line whose pairwise separations are at least the geometric means of their marks. The limit depends only on mu.
> 2. A linear program on words (Theorem 4.1). With k quantile types and words of length r, a finite linear program encloses E(mu)/pi in an interval of width M(1/k+1/r)/pi. The upper side rests on a combinatorial recovery step: a rational optimal vertex is assembled into a batch with exactly the prescribed counts.
> 3. An explicit rate (Theorem [number]). For the quantile sample of any law, the minimum span of n points differs from nE(mu) by at least -M and at most (5/2) M sqrt(n log_2 n). For radii i^p this gives R_p^*(n) = C_p n^{p+1} + O(n^{p+1/2} sqrt(log n)).
> 4. Certified constants. For radii 1,...,n: 0.1405694688 < C_* < 0.140958576058. For radii 1^2,...,n^2: (434+4 sqrt 2)/(1587 pi) <= C_2 < 0.088581212993. The upper bounds are finite rational placements checked pair by pair in integer arithmetic; the lower bounds are proved in the supplement.
>
> I believe the paper fits SIDMA under combinatorial optimization and discrete geometry: the objects are orders and words, the tools are a linear program with an integral recovery argument and a rounding lemma, and the geometry enters through one comparison lemma.
>
> Earlier version. The case of consecutive integer radii appeared in my preprint arXiv:2609.13630 (version 3), which I upload with this submission. Relative to it, the present manuscript (i) proves the limit and the finite-word bounds for every bounded limiting distribution instead of the uniform one, (ii) adds the explicit rate, (iii) replaces the earlier four-block upper bound for C_* by a certified finite placement, which improves it, and (iv) adds the results for square radii. The lower bound for C_* is the one of the preprint; its complete proof is in the supplement. A first-page footnote records this.
>
> Companion paper. arXiv:2607.28654 treats finite n (chain order and certified optima for 3 <= n <= 14). [Its status: unpublished preprint / under review at ...] I upload it as an unpublished reference.
>
> The manuscript has not been published and is not under consideration elsewhere.
>
> Supplementary materials: a 15-page PDF with the proofs of the two lower bounds, and a ZIP archive with the exact-arithmetic scripts and certificate; an index is included.
>
> AI tools were used as stated in the Acknowledgment. I have checked every statement, proof, computation and reference and take full responsibility for them.
>
> I received no funding for this work and have no competing interests.
>
> If it helps the assignment, the paper is closest to the areas of [one or two Associate Editors from D5].
>
> Yours sincerely,
> Maurizio Falconi
> Independent researcher, Parma, Italy
> [email]

Notes. The earlier rejection is not mentioned and need not be (A4). Do not write "adds the explicit rate" unless the rate section is in the submitted PDF. Fill the theorem number of the rate from the final build.

### D2. Keywords
`packing of unequal disks, optimal ordering, combinatorial optimization, linear programming, limit law, convergence rate, computer-assisted bounds`

### D3. MSC 2020
`52C15, 05B40, 90C27, 90C05` (optional `65G30`). See B6 and C14.

### D4. Statements
- **Funding** (title footnote, C1): `\funding{The author received no funding for this work.}`
- **Competing interests.** No SIAM-required place was found. If you want one line, put it in the Acknowledgment: "The author declares no competing interests."
- **Data and code availability.** Keep the existing unnumbered section, with C19 and C20. Before submission: push the tag (R8) and, better, move the certificates into the supplementary zip (R6), so that no claim depends on a live GitHub link.
- **AI use.** C12, after reading the policy page (A6).
- **Files to upload:** `main.pdf` (review option, line numbers); cover letter PDF; `supplement.pdf`; `s1_support.zip`; `SMindex.html`; arXiv:2609.13630v3 PDF as previously circulated work; arXiv:2607.28654 PDF as an unpublished reference.

### D5. Suggested handling editor and reviewers
Only what the cited page prints, plus Crossref records. I know of no relationship between any of them and the author; check for conflicts yourself. Daniel Mathews is not included.

Handling editor (from the masthead, A3):
- **Heiko Röglin** — masthead: Universitaet Bonn. Own page: Professor (W3) of Theoretical Computer Science, University of Bonn, Institute of Computer Science; interests listed: beyond worst-case analysis, cluster analysis, algorithmic game theory, online algorithms. Email printed there: roeglin@cs.uni-bonn.de. URL: https://nerva.cs.uni-bonn.de/doku.php/staff/heikoroeglin
- Alternatives on the masthead: **László Végh** (University of Bonn), **Andrew H. Suk** (University of California, San Diego), **Martin Tancer** (Charles University). Their fit (LP and combinatorial optimization; discrete geometry) is my background knowledge, not verified today.

Reviewers:
1. **Joseph E. Yukich** — Professor of Mathematics, Lehigh University. Interests printed: subadditive Euclidean functionals on random point sets, Euclidean combinatorial optimization, random sequential packing. Relevance: limit constants for geometric optimization functionals. Email printed: joseph.yukich@lehigh.edu. URL: https://www.lehigh.edu/~jey0/
2. **Thomas Rothvoss** — Craig McKibben and Sarah Merner Professor, University of Washington (Mathematics; Allen School). The page lists "A Logarithmic Additive Integrality Gap for Bin Packing" and "Polynomiality for Bin Packing with a Constant Number of Item Types". Relevance: configuration LPs and their rounding, the technique of the rate proof. No email on the page. URL: https://sites.math.washington.edu/~rothvoss/
3. **Sándor P. Fekete** — Prof. Dr., Technische Universität Braunschweig, Abteilung Algorithmik (IBR). Relevance: disk packing with worst-case guarantees (Fekete, Keldenich, Scheffer, "Packing Disks into Disks with Optimal Worst-Case Density", Discrete Comput. Geom. 69 (2022), doi 10.1007/s00454-022-00422-8, Crossref). Email printed: s.fekete@tu-bs.de. URL: https://www.ibr.cs.tu-bs.de/users/fekete/
4. **Thomas Fernique** — Researcher, LIPN (CNRS and Univ. Paris 13). Relevance: packings of disks of several sizes with computer-assisted proofs (Bédaride, Fernique, "Density of Binary Disc Packings: The Nine Compact Packings", Discrete Comput. Geom. 67 (2022) 787–810, doi 10.1007/s00454-021-00348-7, Crossref). The page prints the address as "fernique _at_ lipn.fr". URL: https://lipn.fr/~fernique/
5. **Boris Klemz** — Dr., Universität Würzburg, Lehrstuhl für Informatik I (Algorithmen und Komplexität). Interests printed: algorithms and optimization, computational geometry, graph drawing. Relevance: co-author of the cited paper on weighted disk contact graphs [8]. The page prints only an address pattern, not an address; none is given here. URL: https://www.informatik.uni-wuerzburg.de/algo/team/klemz-boris/

Not included because their pages could not be fetched: the authors of "Placing your coins on a shelf".

---

## Sources and working files
- My files: `editor/p2_web/` (Crossref and zbMATH outputs), `editor/p2_scripts/crossref_check.py`.
- `editor/web/` and `editor/scripts/` hold pages for a different journal (Journal of Global Optimization) saved by another pass. They are not mine and were not used or changed.
- Fallback venue (Beiträge zur Algebra und Geometrie): not researched in this pass.
