# arXiv replacement: Paper II, 2609.13630 v4 → v5

Version 5 carries the manuscript prepared for SIDMA at tag
`paper-ii-sidma-r4`, without line numbers. What changes with respect to v4
is in [`REPLACEMENT_NOTE.md`](REPLACEMENT_NOTE.md).

**Where.** Log in at <https://arxiv.org/user>, find `2609.13630` under
“Articles You Own” and use its **Replace** action. If a replacement draft
is already listed there, continue that draft. Help page:
<https://info.arxiv.org/help/replace.html>.

**File to upload.** [`arxiv_p2_v5_source.tar.gz`](arxiv_p2_v5_source.tar.gz),
and nothing else. Remove the files of the previous version if the form
lists them. The tarball holds `00README.json`, which tells arXiv to compile
`main.tex` alone with pdfLaTeX on TeX Live 2025, and the supplement as
ancillary files under `anc/`.

**After arXiv compiles.** Compare its PDF with [`main.pdf`](main.pdf):
14 pages, no line numbers, the title below, and three ancillary files
(`README.txt`, `s1_support.zip`, `supplement.pdf`).

## Form fields, in order

| Field | Value |
|---|---|
| License | Keep the license of the record (arXiv.org perpetual, non-exclusive license 1.0). |
| Title | `The minimum central circle for prescribed radius profiles` (unchanged) |
| Authors | `Maurizio Falconi` (unchanged) |
| Abstract | Paste [`ABSTRACT.txt`](ABSTRACT.txt), the abstract of v4. |
| Comments | Paste [`COMMENTS.txt`](COMMENTS.txt) (398 characters; arXiv accepts at most 400). |
| Primary category | `math.MG` (unchanged) |
| Cross-list | `cs.CG` (unchanged) |
| MSC class | `52C15, 52C26, 90C05, 05B40, 90C27` (unchanged) |
| Report number, journal reference, DOI | Leave empty. |

## What is not checked here

arXiv's own compilation. The tarball was compiled in an empty directory
with pdfTeX on TeX Live 2025, three passes, no warning about references,
and its extracted text equals that of the build with the supplement
linked. That is the closest local test; it is not arXiv's build.
