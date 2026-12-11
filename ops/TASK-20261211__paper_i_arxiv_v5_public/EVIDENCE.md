# Evidence

## Environment

```text
repository_head=882fa5f (main, fast-forwarded from de34765 at startup)
platform=Windows 11 (x86_64), Git Bash; arXiv's public pages over HTTPS, no login
python=3.14.3, pypdf 6.14.2, pdftotext (Xpdf) 4.00, curl
dependency_source=not applicable (no package code run)
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The latest public version of 2607.28654 is v5, dated 2026-12-10 09:02:01 UTC, 99 KB | engineering fact | arXiv API; abstract page; `/abs/2607.28654v6` answers 404 | yes, arXiv's own records | read on 2026-12-11 between 07:35 and 07:42 UTC |
| It was announced in the mailing of 2026-12-11 | engineering fact | cs.CG listing “new” for Friday 11 December 2026, replacements, entry [5] | yes | the hour of the announcement is not observed |
| Title, author, abstract, comments, MSC classes, primary category and license are those of the package; no journal reference, DOI, report number or ACM class | engineering fact | [`checks/compare_public_metadata.py`](checks/compare_public_metadata.py): every field equal as a string | yes (arXiv's record against the tracked files) | the license is read as the link of the abstract page |
| The public PDF has the 31 pages of `main.pdf`: same content streams, font dictionaries, font programs, figures, page boxes, links and outline | engineering fact | [`checks/compare_public_pdf.py`](checks/compare_public_pdf.py), part 2: 31 of 31 pages on each comparison | yes (arXiv's build; the script shares no code with the build) | objects compared, not rendered pixels; streams by SHA-256 |
| arXiv's additions are the stamp `arXiv:2607.28654v5 [cs.CG] 10 Dec 2026` with a link on page 1, XMP metadata and document information | engineering fact | part 1 (34 unmatched public streams, all typed) and part 2 of the same script | yes | none |
| 18 of the 44 ToUnicode maps differ: 16 gain one to four entries; those of CMEX10 and CMEX9 gain 143 and replace 20 private-use targets | engineering fact | part 2, tables parsed from both files | yes | the maps of the earlier preview PDF were not kept, so they are not compared with these |
| The text extracted from the public PDF is that of `main.pdf` plus 145 characters on 14 pages, all produced by the entries above | engineering fact | part 3 | no (one extractor, Xpdf) | the order of extraction differs on those pages and is not compared |
| The public PDF agrees with what the earlier dossier recorded for the preview PDF: 127 streams in common with `main.pdf`, 27 of `main.pdf` unmatched (8 object streams, 1 cross-reference stream, 18 ToUnicode maps), no page content stream missing | engineering fact | part 1 against the rows of the [earlier evidence](../TASK-20261210__paper_i_arxiv_v5_submission/EVIDENCE.md) | yes | the preview PDF itself was not kept; it had 160 streams and 642099 bytes, the public one 161 and 643327 |
| The cross-list `math.OC` for 2607.28654 is requested as `submit/8513069`, status “submitted” | engineering fact | account page after “Submit cross list” | yes, arXiv's own records | no receipt read; not public: the API still gives `cs.CG` alone |

## Commands and checks

All run in this task. `PUB` is the public PDF, saved outside the
repository; `PKG` is `submission/arxiv_p1_v5`.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `sha256sum PKG/main.pdf PKG/arxiv_p1_v5_source.tar.gz` against `submission/SHA256SUMS` | `4307f863…bbf4` and `b805bd7c…8735`, both equal | the reference is the tracked package | |
| `curl https://export.arxiv.org/api/query?id_list=2607.28654` | 200; one entry, `http://arxiv.org/abs/2607.28654v5`, updated `2026-12-10T09:02:01Z`, category `cs.CG` only | the latest version | |
| `curl https://arxiv.org/abs/2607.28654v5`, `…/abs/2607.28654`, `…/abs/2607.28654v6` | 200, 200, 404; the first two equal once `2607.28654v5` is written `2607.28654` in both | v5 is the latest and the default | |
| abstract page, submission history | `[v1] Thu, 25 Jun 2026 08:45:02 UTC (308 KB)`, `[v2] Tue, 15 Sep 2026 10:14:17 UTC (310 KB)`, `[v3] Mon, 9 Nov 2026 11:24:08 UTC (22 KB)`, `[v4] Wed, 11 Nov 2026 18:18:15 UTC (22 KB)`, `[v5] Thu, 10 Dec 2026 09:02:01 UTC (99 KB)` | the date of v5 is that of the arXiv receipt (04:02:01 EST) | |
| `python -I checks/compare_public_metadata.py API.xml ABS_V5.html PKG` | exit 0, `RESULT: ALL EQUAL`: title 77 characters, abstract 1444, comments 353, MSC 40, author, primary category, each on the API and on the page; subjects “Computational Geometry (cs.CG)”; license link `http://arxiv.org/licenses/nonexclusive-distrib/1.0/`; journal reference, DOI, report number, ACM class absent | the public metadata against `ABSTRACT.txt`, `COMMENTS.txt` and the values of `SUBMIT_HERE.md` | fields arXiv does not publish |
| `curl https://arxiv.org/list/cs.CG/new` | “Showing new listings for Friday, 11 December 2026”; replacements, `[5] arXiv:2607.28654 (replaced)`, the new title | the announcement | its hour |
| `curl https://arxiv.org/abs/2607.28654v1` … `v4`, title | v1, v2: *Arranging circles of radii 1,2,...,n around a central circle: a Supnick TSP and certified finite optima*; v3, v4: *Minimum central circles: chain order, seam obstructions, and exact finite certification* | which versions keep the earlier titles | |
| `curl -L https://arxiv.org/pdf/2607.28654v5` | 200, `application/pdf`, 643327 bytes, SHA-256 `d972f120dea6a7f1ac40fc5527ec4afeefd22ea2ec6ca51e0cb4a30fdfbf6f49`, `Last-Modified: Fri, 11 Dec 2026 02:27:59 GMT`; `…/pdf/2607.28654` gives the same digest | the file compared below | |
| `python -I checks/compare_public_pdf.py PKG/main.pdf PUB "arXiv:2607.28654v5 [cs.CG] 10 Dec 2026"` | exit 0, `RESULT: PASS`; details in the three rows below | | |
| part 1, raw streams | reference 154, public 161, common 127. Only in the reference, 27: 8 `ObjStm`, 18 ToUnicode maps, 1 `XRef`. Only in the public file, 34: 8 `ObjStm`, 19 ToUnicode maps, 1 `XRef`, 1 `Metadata/XML` (1588 bytes), 1 `XObject/Form` (255, the stamp), 1 `CIDFontType0C` (3208, the stamp's font), three untyped of 2, 3 and 51 bytes (`q`, `Q`, `/ArXivWatermark Do`) | every stream of arXiv's file that is not in the package is accounted for | the eight object streams are not opened here; part 2 reads the objects they hold |
| part 2, object model | 31 pages each. Page boxes, content streams, font dictionaries, ToUnicode, XObjects, other entries, links: 31 of 31 pages each. Font programs: 39 in page resources and 44 with those of the figures in the reference; 39 and 45 in the public file; none of the reference missing; the one more is `NimbusRoman-Regular`, the stamp's. Page 1 only: three more content streams, the form `/ArXivWatermark` with its fonts, one link to `https://arxiv.org/abs/2607.28654v5`. ToUnicode maps: 26 identical, 16 supersets (CMMI5 to CMMI10 and CMMIB10, 160 to 164 entries; CMSY5 to CMSY10, CMBSY7 and CMBSY10, 163 to 164; MSBM10, 145 to 149), 2 supersets with private-use targets replaced (CMEX10, CMEX9: 33 to 176 entries, 20 with another target). Outline: 40 titles, equal. Document information: creator and producer changed, the empty `Keywords` and `Subject` dropped, `DOI`, `License` and `arXivID` added | the objects that draw each page are those of the package PDF | pixels |
| part 3, text | stamp found on page 1; 53256 characters in the reference, 53435 in the public file (34 are the stamp); 17 pages identical; 14 pages (3, 9, 10, 11, 20, 22, 23, 24, 25, 27, 28, 29, 30, 31) with the reference characters plus 145 that only the public maps give: `(` 13, `)` 13, U+20D3 8, `↦` 1, `∏` 1, `∑` 19, `√` 12, `∫` 6, floor and ceiling brackets 4, variation selectors U+FE01 to U+FE04 68; no page failing | what a reader copies or searches | the order of the characters on those 14 pages |
| control: `compare_public_pdf.py PKG/main.pdf PKG/main.pdf` | exit 0; 154 of 154 streams; 31 pages identical text | the script passes an identical file | |
| control: the same with the two arguments swapped | exit 1; page 1 fails on content, font dictionaries, ToUnicode, XObjects, links; one font program missing; 27 other pages fail on ToUnicode | the script sees the stamp and the direction of the map differences | |
| control: `compare_public_pdf.py PKG/main.pdf submission/arxiv_p2_v5/main.pdf` | exit 1; 31 against 14 pages; content 0 of 31 | the script fails another paper | |
| `https://arxiv.org/user` in the author's Chrome, first attempt | arXiv's login page | whether the cross-list could be requested | |
| the same after the author's login: “Cross” action of 2607.28654 | `submit/8513069/cross`, “Add a cross list to 2607.28654”; title, author, abstract, comments of v5; primary `cs.CG`; no cross list; no certification asked | the form acts on this record and changes nothing else | |
| “Mathematics”, “Optimization and Control”, “Add” | “Cross-list categories saved.”; “Cross lists: Optimization and Control (math.OC)” | the category added is the one the author chose | |
| “Submit cross list”, then the account page | “Cross list submitted”; `submit/8513069`, “Cross list of 2607.28654”, “submitted” | arXiv's record of the request | the announcement; arXiv's e-mail receipt, not read |
| `curl https://export.arxiv.org/api/query?id_list=2607.28654` at `07:52:08Z` | `2607.28654v5`, category `cs.CG` only | the cross-list is not public yet | |

The public PDF and the saved arXiv answers are not added to the
repository: the PDF is arXiv's own file, identified above by its digest.

## Artifact and provenance checks

- artifact path: `submission/arxiv_p1_v5/arxiv_p1_v5_source.tar.gz`,
  `submission/arxiv_p1_v5/main.pdf` (read only)
- generating source/command: built from `paper-i-jogo-r3` in
  `TASK-20261209__paper_i_r3_tag_rebuild`; not rebuilt here
- input/version: arXiv:2607.28654v5 as served on 2026-12-11
- generation commit: not applicable
- schema/hash: package files equal to `submission/SHA256SUMS`; public PDF
  `d972f120dea6a7f1ac40fc5527ec4afeefd22ea2ec6ca51e0cb4a30fdfbf6f49`
- independent verifier: arXiv's compilation and records
- reproducibility limitation: arXiv may rebuild a PDF from its source, so
  the digest holds for the file served on this date

## Failed checks and negative evidence

- the earlier dossier's `checks/compare_pdf_text.py` cannot run on this
  machine: `UnicodeDecodeError`, because this `pdftotext` writes Latin-1
  by default. Not modified; replaced by part 3 of the new script
- the first metadata comparison reported the comments of the abstract
  page as different: the page replaces the URL by a link with the text
  “this https URL”. The stored field, read through the API, is equal
- the first PDF comparison with ToUnicode tables, links and text failed
  on 15 pages. The differences are real and are the ones recorded above;
  the earlier dossier's “ToUnicode maps with a few more entries” holds
  for 16 of the 18 maps and not for the two extension fonts
- no renderer on this machine (`pdftoppm`, PyMuPDF absent): no pixel
  comparison
- the first attempt at the cross-list stopped at arXiv's login page; it
  was made after the author's login

## Final diff inspection

- `git status --short`: the four changed files and this folder, nothing
  else, at each of the two commits
- complete `git diff` inspected: yes
- untracked additions inspected directly: yes, the five files of this
  folder read in full
- direct whitespace check for untracked additions:
  `git diff --no-index --check /dev/null <file>` on each, no output
- `git diff --check`: no output
- protected paths unexpectedly changed: none; `sha256sum -c SHA256SUMS`
  in `submission/`, 23 lines OK
- generated files unexpectedly changed: none

## Residual uncertainty

No page was rendered and compared pixel by pixel: that the public PDF
shows the same pages is inferred from the equality of every object that
draws them. The source and the HTML version that arXiv serves for v5 were
not compared with the package. The cross-list `math.OC` is requested and
not announced: it is not among the public categories yet.
The hosted CI runs of `882fa5f` were not read.
