# arXiv replacement: Paper I, 2607.28654 v4 → v5

Reference [28] of this version cites <https://arxiv.org/abs/2609.13630v5>,
which was the version on the arXiv page of Paper II on 2026-12-09.
Remark 5.3, Section 10 and the comments field send the reader to the tag
`paper-i-jogo-r3`, which exists on the remote since 2026-12-09 (commit
`55d16bf`).

**Where.** Log in at <https://arxiv.org/user>, find `2607.28654` under
“Articles You Own” and use its **Replace** action. Help page:
<https://info.arxiv.org/help/replace.html>.

**File to upload.** [`arxiv_p1_v5_source.tar.gz`](arxiv_p1_v5_source.tar.gz),
and nothing else. Remove the files of the previous version if the form
lists them. It holds `00README.json` (pdfLaTeX, TeX Live 2025,
`main.tex` as the only top-level file), the Springer class, the compiled
bibliography `main.bbl` and the six figures. arXiv does not ask for a
hand-written `00README.json`; this one repeats the settings of the public
versions of this record.

**After arXiv compiles.** Compare its PDF with [`main.pdf`](main.pdf):
31 pages, the title below, date “December 9, 2026” on the first page.

**Submitted on 2026-12-10** as `submit/8505486`, with this tarball alone
and the fields below; arXiv's PDF contains every page content stream and
font program of `main.pdf` byte for byte, plus arXiv's stamp
([evidence](../../ops/TASK-20261210__paper_i_arxiv_v5_submission/EVIDENCE.md)).

**Public as v5**, read on 2026-12-11: <https://arxiv.org/abs/2607.28654v5>,
with the fields below and the pages of `main.pdf`
([evidence](../../ops/TASK-20261211__paper_i_arxiv_v5_public/EVIDENCE.md)).

## Form fields, in order

| Field | Value |
|---|---|
| License | Keep the license of the record (arXiv.org perpetual, non-exclusive license 1.0). |
| Title | `Exact global bounds for minimum central circles with prescribed integer radii` |
| Authors | `Maurizio Falconi` |
| Abstract | Paste [`ABSTRACT.txt`](ABSTRACT.txt). |
| Comments | Paste [`COMMENTS.txt`](COMMENTS.txt) (353 characters; arXiv accepts at most 400). |
| Primary category | `cs.CG` (unchanged) |
| Cross-list | none in the replacement form. `math.OC`, chosen by the author on 2026-12-10, was requested with the “Cross list” action on 2026-12-11, after the announcement of v5 (`submit/8513069`, “submitted”). |
| MSC class | `90C26, 90C57, 52C15, 52C26, 65G30, 68V05` |
| Report number, journal reference, DOI | Leave empty. |

## What is not checked here

arXiv's own compilation, when this package was built; it was checked at
the submission of 2026-12-10 (see above). The tarball was compiled in an
empty directory with pdfTeX 1.40.28 (TeX Live 2025), three passes, and its
extracted text equals that of the JOGO PDF.
