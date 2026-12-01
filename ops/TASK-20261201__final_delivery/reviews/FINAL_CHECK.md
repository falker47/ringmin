# Final independent check of the four packages

Date: 2026-12-01. Checked: `<home>\sources\ringmin\submission\` at `delivery/packages` = `f051bba` (clean tree).
Report only: nothing was edited, committed, pushed, uploaded or submitted.
Logs, fetched pages and scripts are next to this file (`logs_*.txt`, `web\`, `scripts\`, `txt\`).

## 1. Result table

| # | Check | Verdict | Evidence |
|---|---|---|---|
| 1a | Tags point to one commit | PASS | `git ls-remote --tags`: `paper-ii-sidma-r1^{}` and `paper-i-jogo-r1^{}` both `4f4ed03d…` (= `main`). `logs_lsremote.txt` |
| 1b | Rebuild from a fresh clone of the tag | PASS | `python submission/build_packages.py --output-dir rebuild` exit 0 (pages: P2 14 + 15, P1 29). All 20 produced files are **byte-identical** to the shipped ones; all PDFs also text-identical. `logs_rebuild.txt`, `logs_compare.txt` |
| 1c | `sha256sum -c SHA256SUMS` | PASS | 20/20 OK |
| 2a | arXiv tarballs compile as arXiv would (pdfLaTeX, `main.tex` only, 3 passes, no BibTeX, no SOURCE_DATE_EPOCH) | PASS | Both: exit 0 on all passes; no undefined reference/citation, no missing file, no overfull box; inputs only from the tarball and TeX Live 2025 (TinyTeX); 14 and 29 pages; extracted text equals the shipped `main.pdf`. `logs_arxiv_compile.txt` |
| 2b | arXiv PDFs: no line numbers, no review banner | PASS | pypdf: banner "This manuscript is for review purposes only" on 0/14 pages (arXiv) vs 14/14 (SIDMA); no margin numbers |
| 2c | Tarball members | PASS with remarks | No absolute paths, backups, hidden files, large files (max 406 KB) or bad names; text members LF. Figures, `.bbl`, class files present. Unused members: see C1. `sn-jnl.cls` has CR-only line endings (compiles). `logs_tar_members.txt` |
| 2d | Paper II ancillary files | PASS | `anc/supplement.pdf` (15 pages, no JavaScript, hash = `arxiv_p2_v4/supplement.pdf`), `anc/s1_support.zip` (hash = SIDMA file), `anc/README.txt`; matches COMMENTS.txt |
| 2e | Conformity with arXiv help pages (read today) | PASS with remarks | See section 4 |
| 3a | SIDMA package vs readable SIDMA pages | PASS with defects S4, S9, C7 | `web\sidma_browser_quotes.txt` |
| 3b | SIDMA package vs epubs.siam.org pages (editorial policy, author instructions, AI policy, masthead) | NOT VERIFIABLE | Cloudflare bot check in curl and in the browser; not bypassed |
| 3c | JOGO package vs submission guidelines and Springer Nature AI pages (read today) | PASS with defects S5, S7, C4, C5 | `web\jogo_guidelines.txt`, `web\sn_ai1.txt`, `web\sn_ai2.txt`, `web\sn_latex.txt` |
| 4a | Placeholders / leftovers in the PDFs | PASS with defects S1, S2, S8 | No `??`, TODO, DATE, `[commit…]`, `author:`. "Ringmin" as a name: see S8 |
| 4b | Cross-references | PASS | No reference to an undefined label, no duplicate label, every cited key in the `.bbl` and vice versa (P1 29, P2 22). One wrong pointer in prose: S1 |
| 4c | Title / abstract / keywords / MSC vs SUBMIT_HERE, ABSTRACT.txt, COVER_LETTER | PASS | Both `ABSTRACT.txt` equal the TeX abstracts after whitespace normalisation (198 and 181 words); titles, keywords (7 / 6) and MSC lists equal |
| 4d | Theorem numbers and page counts quoted in package texts | PASS | P2: Theorems 3.2, 4.1, 5.1, Section 5, 14 + 15 pages. P1: Theorem 3.2, Remark 5.3, Section 6, Section 10, Appendix C, 29 pages, 6 figures. Companion paper is reference **[28]** in P1 |
| 4e | SIDMA PDF has line numbers, arXiv PDF does not | PASS | 524 numbered lines vs none; texts otherwise equal |
| 4f | Fonts embedded, no personal path in metadata | PASS | pypdf: 0 non-embedded fonts in all PDFs and figures (Type 1 / Type 0, no Type 3); metadata = title, author name, pdfTeX. `pdffonts` is not installed. `logs_pdfcheck.txt` |
| 4g | Numbers printed in the PDFs vs the artefacts at the tag | PASS | All 24 endpoints of Tables 2 and 5 equal the certificates; coverage sums 268,648 and 3,374,988,556 add up; every command printed in the two papers that I ran exits 0 with PASS (`logs_printed_commands.txt`). Not run: the original verifier at commit `6c16af4` |
| 5a | Every URL fetched once (79 URLs) | PASS | 64 × 200, 1 × 202; 8 publisher pages 403 after a correct DOI redirect; 2 SIAM pages 403; 2 GitHub 429 (confirmed with `gh api`); MSE 403 (confirmed with the Stack Exchange API); **only dead link: `https://arxiv.org/abs/2609.13630v4` (404), the expected one**. `logs_links.txt` |
| 5b | Bibliography DOIs vs Crossref | PASS | All Crossref DOIs: title, authors, journal, volume, pages, year agree (flags in `logs_crossref.txt` are accents, braces and book-series fields). `10.20382/jocg.v9i1a10` is not in Crossref but resolves (200) |
| 5c | Repository links use a tag or full hash that exists; paths exist | PASS with defect S1 | Tag paths, commit `3beb8d70…` (4 notes), commit `6c16af4…`, `ringmin-squared@1d0a5dea…` all exist; both repositories public. `logs_repo_links.txt` |
| 5d | Every text that depends on v4 says so | PASS with defect S6 | `arxiv_p1_v5/SUBMIT_HERE.md`, `arxiv_p1_v5/REPLACEMENT_NOTE.md`, `p1_jogo/SUBMIT_HERE.md`, `p1_jogo/COVER_LETTER.md` (notes), `p2_sidma/COVER_LETTER.md` (notes), `AUTHOR_ACTIONS_IT.md` |
| 6a | Files named in AUTHOR_ACTIONS_IT.md exist; relative links resolve | PASS | 0 missing targets |
| 6b | Order is safe (Paper II on arXiv first) | PASS with defect S6 | Steps 1 → 2 → 3 → 4 |
| 6c | No invented e-mail address | PASS | The four addresses in the two `SUGGESTED_REVIEWERS.md` are printed on the pages given as their source (fetched today) |
| 6d | Facts about people | PASS / partly NOT VERIFIABLE | JOGO: Butenko is Editor-in-Chief, Locatelli (Parma) is on the board, no suggested reviewer is on the board (page read). Reviewer affiliations and the two DCG papers confirmed. SIDMA masthead and "Maya Stein, Editor-in-Chief": page not readable; a search-engine snippet of that page says "Editor-in-Chief Maya Stein University of Chile" |
| 7 | Hosted CI | PASS | Commit `4f4ed03` (tags, main): CI and "Paper II LaTeX" success on `main` and both tags. `f051bba` (PR #31, open, mergeable): CI (push and PR), "Paper II independent verification", "Paper II quadratic lower bound", GitGuardian all success. `logs_ci.txt` |

## 2. Defects, worst first

### Blocking (a decision that can only be taken before the first upload)

**B1. The tag that both manuscripts cite publishes the author-only notes.**
Both PDFs send the reader to `https://github.com/falker47/ringmin` at `paper-ii-sidma-r1` / `paper-i-jogo-r1`. That tag (public, = `main`) contains `submission/` with, among others:
- [line removed on 2026-12-01: author-private context, not part of the check]
- [line removed on 2026-12-01: author-private context, not part of the check]
- `submission/p2_sidma/AI_USE_STATEMENT_DRAFT.md` lines 20–22: "The rate theorem of Section 5 was first drafted by Claude. … No human other than you has checked that proof."
- `submission/VOICE_NOTES.md`: "prose that this delivery added in your name".
- `submission/p1_jogo/SUGGESTED_REVIEWERS.md`: the remark on Marco Locatelli.

A referee who follows the paper's own link can read them. The printed SIDMA statement says only "AI tools … were used for proof exploration, software, drafting and adversarial checks", and SIAM's AI policy page could not be read by me either (see section 5).
Fix, one of: (a) accept it knowingly and make the printed AI statement of Paper II say what the repository says; (b) remove the author-only notes from the public tree and cut `-r2` tags (the tag name is printed in both PDFs, so PDFs and packages must be rebuilt). Either way the decision belongs before step 1, because after the uploads the tag is frozen into four public documents.

### Should fix

**S1. Paper I, Remark 5.3 points to the wrong revision.**
`main.pdf` p. 7: "It is recorded in the notes research/SUPNICK_SEAM_SEQUENCES.md and … of the repository revision cited in Section 10. An independent interval-arithmetic certificate in research/fable_sprint_2026-11/seam of the same revision confirms…". Section 10 cites two revisions, first commit `6c16af42…`, then the tag. At `6c16af42…` the folder `research/fable_sprint_2026-11/seam` does not exist (GitHub API 404) and `SUPNICK_SEAM_SEQUENCES.md` is an older file (14,376 bytes vs 15,313 at the tag).
Fix: "of the repository at tag `paper-i-jogo-r1`" in both sentences (needs a rebuild).

**S2. `s1_support.zip` (SIDMA supplementary file and arXiv ancillary file) carries an older supplement and workflow jargon.**
- `lower_supplement/supplement.pdf` (14 pages): title "A standalone proof of the lower endpoint in Proposition 7 of the Ringmin asymptotic sequel", dated "23 October 2026 — Journal supplement for independent review", abstract "…asymptotic central-circle constant of Ringmin… does not revise that manuscript or assert external scientific acceptance"; PDF title "Ringmin Proposition 7: standalone lower-bound supplement".
- `lower_supplement/README.md` line 94: "Review State Registry, journal submission, arXiv updates and finite global enumeration are outside this task."; `VERIFICATION.md` line 93: "Earlier authoring failures were retained in the task evidence: PowerShell…".
- The new `supplement.pdf`, SM12, has the same register: "the older finite-paper v2 source is not used as the target", "no checkout history or old task dossier is required", and the internal path `paper_assets/asymptotic_sequel/ringmin_asymptotic.tex`.
A referee receives two different supplements, one of them prepared for an earlier journal round. `verify.py` hashes these files, so they cannot simply be deleted.
Fix: either state in `SMindex.html` that the archive contains the 23 October 2026 version of S1 under its earlier title, or rebuild the archive and its manifest without the old PDF/TeX and with neutral README text (new tag revision).

**S3. The Zenodo record cited by Paper I names another journal.**
Reference [29] / Section 10 → `https://doi.org/10.5281/zenodo.22849826`: version field `v1.1.0-dcg-presubmission`. The GitHub release marked "Latest" is titled "Ringmin 1.1.0-dcg-presubmission - finite DCG pre-submission companion". The JOGO cover letter does not mention earlier submissions.
Fix: make the new Zenodo version / GitHub release from `paper-i-jogo-r1` before step 4 (now listed as optional in `AUTHOR_ACTIONS_IT.md`), or accept it knowingly. The DOI printed in the PDF stays the old version unless the manuscript is rebuilt.

**S4. SIDMA reference style: journal names are not abbreviated.**
Rule (sidma.siam.org author instructions, read today): "titles of journals should be abbreviated in accordance with Mathematical Reviews". `p2_sidma/main.pdf` references print full names: "Operations Research Letters", "Journal of Computational Geometry", "Proceedings of the Cambridge Philosophical Society", "SIAM Review", "European Journal of Operational Research", "Mathematische Zeitschrift", "IEEE Transactions on Computers", "SIAM Journal on Computing", "The Annals of Probability", "Theory of Probability & Its Applications".
Fix: abbreviate in `references.bib` (Oper. Res. Lett., J. Comput. Geom., Proc. Cambridge Philos. Soc., SIAM Rev., European J. Oper. Res., Math. Z., IEEE Trans. Comput., SIAM J. Comput., Ann. Probab., Theory Probab. Appl., Acta Numer., Ann. of Math. (2), Artificial Intelligence, Oper. Res.) and rebuild. Not a reason for rejection at first submission.

**S5. `p1_jogo/AI_USE_STATEMENT_DRAFT.md` paraphrases the Springer Nature policy inaccurately.**
File: "undisclosed use for core reasoning is not permitted". Page (using-ai-in-research, read today): Red, not permitted: "Generating hypotheses, analyses, or conclusions without human oversight" — defined by missing oversight, not by missing disclosure. The file also omits the Amber requirement on the manuscript-preparation page: "all AI‑generated or assisted content must be clearly labelled". The printed statement lists "manuscript drafting" without saying which parts.
Fix: quote the two rows in the draft and let the author decide whether the statement must name the drafted parts (VOICE_NOTES.md already lists them).

**S6. `AUTHOR_ACTIONS_IT.md`, step 2: "lo stesso giorno o dopo il passo 1" conflicts with the SIDMA cover letter.**
The letter says "Version 4 of the preprint is the present manuscript", and its own note says this is true only once v4 is public. arXiv announces a replacement at the next mailing, not on upload.
Fix: "dopo che v4 è pubblico; se invii prima, togli la frase «Version 4 of the preprint…»".

**S7. `p1_jogo/SUBMIT_HERE.md` upload table vs Springer's Editorial Manager guidance.**
- It says to upload `references.bib` **and** `main.bbl`. Springer LaTeX support page (read today): "Either .bbl or .bib files are accepted … Please note a .bbl file should only be uploaded if referenced (via “import”) in the main manuscript (.tex) file."
- `latex_source.zip` already contains `main.pdf` (same hash as `p1_jogo/main.pdf`); "upload its files one by one … plus `main.pdf`" uploads it twice, and as item type "Manuscript" it may be merged into the PDF that Editorial Manager builds.
Fix: upload `references.bib` + `sn-mathphys-num.bst` (not `main.bbl`), and `main.pdf` once, under a non-compiled item type if the form offers one. Item types are behind the login: not verifiable here.

**S8. "Ringmin" as an undefined name in Paper II.**
`main.pdf` p. 10: "A sharper comparison is available in the Ringmin-squared project [7, bounds (22)–(23)]"; reference [7]: "Unpublished research note in Power-Ringmin: Quadratic Radii, repository falker47/ringmin-squared, commit 1d0a5de".
Fix: "in the author's research note [7, bounds (22)–(23)]"; needs a rebuild.

**S9. SIDMA asks for "e-mail address and institution" of suggested reviewers.**
`p2_sidma/SUGGESTED_REVIEWERS.md` has no address for Rothvoss, Fernique and Klemz, and none for the Associate Editors Végh, Suk, Tancer. Fix: the author copies them from the pages or leaves those names out.

### Cosmetic

- **C1. Unused files in the arXiv tarballs.** Rule (submit_tex): "do not include extraneous files … anything that … is not needed for processing". P2: `siamplain.bst` (no `.bib` in the tarball). P1: `references.bib`, `sn-mathphys-num.bst` (arXiv "will use the .bbl file if it is present").
- **C2. Hand-written `00README.json`.** Rule (00README page): "It is not required (nor recommended) to manually create this file prior to submission". If the upload page objects, delete it there; `main.tex` is the only file with `\documentclass`.
- **C3. `arxiv_p1_v5/SUBMIT_HERE.md`** lacks the sentence that P2's has: "Remove the files of the previous version if the form lists them."
- **C4. Paper I, table order.** JOGO: "Tables should always be cited in text in consecutive numerical order." The caption of Fig. 4 cites Table 4 before Tables 2 and 3 are cited.
- **C5. Paper I, reference list.** JOGO: "should only include works … that have been published or accepted for publication … unpublished works should only be mentioned in the text"; [2] (Stack Exchange), [4] (web site), [28] (preprint), [29] (Zenodo) are in the list. Journal names are in full (allowed: "If you are unsure, please use the full journal title").
- **C6. `SUGGESTED_REVIEWERS.md` details.** P2: Fekete's paper is "Discrete Comput. Geom. 69" = 2023 in print (online 2022). P1: "none found" for Cafieri and Markót, but the Springer article pages given as source print an `enac.fr` and a `univie.ac.at` address.
- **C7. SIDMA supplementary files.** "we strongly suggest" one archive when there is more than one file; "it is recommended that a corresponding TXT file also be included" inside a ZIP. The package has two files and no TXT index in the ZIP (it has `README.md`, `MANIFEST.json`, and a hidden `.gitattributes`).
- **C8. `p2_sidma/AI_USE_STATEMENT_DRAFT.md`** quotes "Version 2.0 — Effective May 2026" for a page that the same file says could not be read. Give the source or delete.
- **C9. Cover letters.** `[licence: as shown on the arXiv record]` can be filled: both records show the arXiv.org perpetual non-exclusive licence 1.0. `AUTHOR_ACTIONS_IT.md` does not say to delete the "DRAFT" heading and the "Notes for the author" block before saving the PDF.
- **C10. Paper I first page**: "E-mail(s): …;" ends with a semicolon (class output); printed date "December 1, 2026" will precede the upload day.
- **C11. arXiv ancillary rule** "TeX files should not be included in the ancillary file directory": `supplement.tex` is inside `anc/s1_support.zip`, not loose in `anc/`. Probably accepted.
- **C12. `arxiv_p2_v4/REPLACEMENT_NOTE.md`**: "apart from the line numbers and the review banner" is correct; `pdftotext` does not extract the banner, pypdf does.

## 3. Journal requirements, item by item

SIDMA (sources: the two sidma.siam.org pages read today; quotes in `web\sidma_browser_quotes.txt`).

| Requirement (quoted) | Package | Result |
|---|---|---|
| "Manuscript file in PDF format … Figures … must be embedded "inline"" | `p2_sidma/main.pdf`, 2 figures inline | PASS |
| "Title and running title", "Abstract" | `SUBMIT_HERE.md` values = PDF | PASS |
| "Postal addresses, Work telephone numbers, E-mail" | left to the author, stated | PASS |
| "Contact information (e-mail address and institution) of suggested editors and/or peer reviewers, if any" | partly missing | S9 |
| "an index of the Supplementary Materials … brief description and a justification" | `SMindex.html`: File / Type / Contents / Justification for both files | PASS; template itself not readable |
| Allowed types "PDF …"; code "within … ZIP" | `supplement.pdf`, `s1_support.zip` | PASS; C7 |
| [line removed on 2026-12-01: author-private context, not part of the check] | | |
| "titles of journals should be abbreviated in accordance with Mathematical Reviews" | full titles | S4 |
| "Illustrations must be numbered consecutively and cited in the text" | Fig. 1, Fig. 2 cited in order | PASS |
| Line numbers, abstract ≤ 250 words, running title ≤ 50 characters, MSC/keywords, earlier-version disclosure, where the AI statement must stand | — | NOT VERIFIABLE (epubs.siam.org pages) |

JOGO (source: https://link.springer.com/journal/10898/submission-guidelines, read today).

| Requirement (quoted) | Package | Result |
|---|---|---|
| "provide all relevant editable source files" / "original source (including all style files and figures) and a PDF version of the compiled output" | `latex_source.zip`, `main.pdf` | PASS |
| "Please do not use subfolders for your LaTeX submission" | flat archive | PASS |
| Title page: title, name, "institution, (department), city, (state), country", "active e-mail address of the corresponding author", ORCID "if available" | p. 1 of the PDF; ORCID left to the author | PASS |
| "abstract of 150 to 250 words" | 181 words | PASS |
| "4 to 6 keywords" | 6 | PASS |
| "Statements and Declarations" with Competing Interests, Funding, data availability ("All original research must include a data availability statement"), "placed … before the reference list" | pp. 15, before References | PASS |
| "Use of an LLM should be properly documented in the Methods section (… or a suitable alternative part)" | Statements and Declarations | PASS; see S5 |
| "Reference citations in the text should be identified by numbers in square brackets"; DOIs "as full DOI links" | yes | PASS; C5 |
| "Name your figure files with "Fig" and the figure number"; "Figures should always be cited in text in consecutive numerical order" | `Fig1.pdf`…`Fig6.pdf`; first citations 1–6 in order | PASS |
| "Tables should always be cited in text in consecutive numerical order" | Table 4 early in a caption | C4 |
| "decimal system of headings with no more than three levels" | at most A.6.1 | PASS |
| Suggested reviewers: "institutional email address … or … a link to a personal homepage, a link to the publication record or a researcher or author ID in the submission letter" | a link or ORCID for each | PASS |
| "mention any unpublished material … in a cover letter" | companion paper named | PASS |
| Line numbers | not asked for on the page | PASS |
| Editorial Manager "Compiles files to PDF via TexLive 2018" | stated in the package; not testable | NOT VERIFIABLE |

## 4. arXiv rules (read today)

| Rule and URL | Tarballs |
|---|---|
| "We ask that articles be replaced no more than once per week." — https://info.arxiv.org/help/replace.html | Last versions of both records: 11 Nov 2026. Conforms |
| "Remember to merge your original comments with the new ones." — same page | Both `COMMENTS.txt` are complete on their own. Conforms |
| "Revisions after version 5 are not listed in the daily email subscriptions." — same page | Paper I becomes v5; a later correction (v6) would not be mailed. So the version check in step 3 matters |
| "Ancillary files are included … by placing them in a directory anc at the root" — https://info.arxiv.org/help/ancillary_files.html | P2 conforms; C11 |
| "the name of the .bbl file must match the name of the main .tex file" — https://info.arxiv.org/help/submit_tex.html | `main.bbl` / `main.tex` in both. Conforms |
| "Do not submit in double-spaced "referee" mode" — same page | No review option. Conforms |
| "arXiv recommends against using the \today macro" — same page | P1 date is fixed text; P2 prints no date. Conforms |
| "do not include extraneous files" — same page | C1 |
| `texlive_version`: "At the moment this is 2025 (the current version) and 2023"; `usage`: "toplevel" \| "include" \| "ignore" — https://info.arxiv.org/help/00README.html | Both files valid by the published format; C2 |

## 5. Not verifiable

1. `epubs.siam.org` (editorial policy, instructions for authors, AI policy, editorial board), `www.siam.org/journals/SMindex.html` and `www.siam.org/journals/sidma/authors.php`: Cloudflare bot check in curl and in the browser. Therefore not confirmed: the 250-word and 50-character limits, the earlier-version rule, where SIAM wants the AI statement, the SMindex template, the four Associate Editors and their affiliations, and Maya Stein as Editor-in-Chief (search snippet only).
2. arXiv's own compilation, and whether its upload page accepts a hand-written `00README.json` with `ignore` entries for `anc/`.
3. Editorial Manager: the build with TeX Live 2018, the item types, every field behind the two logins.
4. Whether `sn-jnl.cls` and `sn-mathphys-num.bst` equal Springer's December 2024 package (not downloaded).
5. Eight publisher landing pages (SIAM, INFORMS, Hindawi) answer 403 to scripts; their DOIs were confirmed through the doi.org redirect and Crossref. `ieeexplore` answered 202.
6. `verify_global_brackets.py` at commit `6c16af4…` was not run; the certificate SHA-256 printed in Paper I was found in repository files, not recomputed.
7. The mathematics of either paper; SIAM's "lines one point or thicker" rule for the two figures.
