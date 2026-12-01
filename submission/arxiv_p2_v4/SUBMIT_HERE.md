# arXiv replacement: Paper II, 2609.13630 v3 → v4

This is the first of the four uploads. Paper I cites this version, so the
others wait for it.

**Where.** Log in at <https://arxiv.org/user>, find `2609.13630` under
“Articles You Own” and use its **Replace** action. If a replacement draft
is already listed there, continue that draft. Help page:
<https://info.arxiv.org/help/replace.html>.

**File to upload.** [`arxiv_p2_v4_source.tar.gz`](arxiv_p2_v4_source.tar.gz),
and nothing else. Remove the files of the previous version if the form
lists them. The tarball holds `00README.json`, which tells arXiv to compile
`main.tex` alone with pdfLaTeX on TeX Live 2025, and the supplement as
ancillary files under `anc/`. arXiv does not ask for a hand-written
`00README.json`; this one follows the form of the public versions of this
record.

**After arXiv compiles.** Compare its PDF with [`main.pdf`](main.pdf):
14 pages, no line numbers, the title below, the supplement listed under
“Ancillary files”.

## Form fields, in order

| Field | Value |
|---|---|
| License | Keep the license of the record (arXiv.org perpetual, non-exclusive license 1.0). |
| Title | `The minimum central circle for prescribed radius profiles` |
| Authors | `Maurizio Falconi` |
| Abstract | Paste [`ABSTRACT.txt`](ABSTRACT.txt). |
| Comments | Paste [`COMMENTS.txt`](COMMENTS.txt). |
| Primary category | `math.MG` (unchanged) |
| Cross-list | `cs.CG` (unchanged). Adding `math.CO` or `math.OC` is your choice; it is not required. |
| MSC class | `52C15, 52C26, 90C05, 05B40, 90C27` |
| Report number, journal reference, DOI | Leave empty. |

The title changes with this version. arXiv shows the new title on the
record and keeps the old one on v1–v3.

## What is not checked here

arXiv's own compilation. The tarball was compiled in an empty directory
with pdfTeX 1.40.28 (TeX Live 2025), three passes, no warning about
references, and its extracted text equals that of the build with the
supplement linked. That is the closest local test; it is not arXiv's
build.
