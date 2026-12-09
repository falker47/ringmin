# Journal of Global Optimization: Paper I

Reference [28] cites Paper II as <https://arxiv.org/abs/2609.13630v5>,
which was the version on the arXiv page on 2026-12-09. Remark 5.3 and
Section 10 send the reader to the tag `paper-i-jogo-r3`, which exists on
the remote since 2026-12-09 (commit `55d16bf`).

**Where.** <https://www.editorialmanager.com/jogo/> (Editorial Manager;
log in or register as Author, then “Submit New Manuscript”). Submission
guidelines: <https://link.springer.com/journal/10898/submission-guidelines>.

**Before you start.**

1. Read Springer Nature's AI policy at
   <https://www.springernature.com/gp/policies/editorial-policies/using-ai-in-research>
   and compare it with [`AI_USE_STATEMENT_DRAFT.md`](AI_USE_STATEMENT_DRAFT.md).
   The statement printed in the manuscript is the draft; if you change it,
   the PDF has to be rebuilt.
2. Put the date in [`COVER_LETTER.md`](COVER_LETTER.md) and fill the two
   bracketed licence fields. Editorial Manager takes the letter as pasted
   text or as a file.

## Files to upload

Unpack [`latex_source.zip`](latex_source.zip) and upload its files one by
one. The guidelines ask for no subfolders, and Editorial Manager builds its
own PDF from the source.

| Item type in Editorial Manager | File |
|---|---|
| Manuscript | `main.tex` (one file; the numerical macros are inlined) |
| Manuscript | `sn-jnl.cls` |
| Manuscript | `sn-mathphys-num.bst` |
| Manuscript | `references.bib` |
| Figure | `Fig1.pdf` … `Fig6.pdf` |
| Manuscript (compiled PDF) | `main.pdf` — 31 pages; the copy in the archive and [`main.pdf`](main.pdf) beside it are the same file, upload it once |

Do not upload `main.bbl`. Springer's guidance is that a `.bbl` file is
uploaded only when the source imports it; this source uses `references.bib`
with `sn-mathphys-num.bst`. The file is in the archive only as a fallback
if the system cannot run BibTeX.

At the end Editorial Manager shows the PDF it built. Compare it with
`main.pdf` before you approve it. Editorial Manager compiles with TeX Live
2018, which could not be tested here. If its build fails, the first lines
to remove from `main.tex` are `\pdfinfoomitdate=1`, `\pdftrailerid{}` and
`\pdfsuppressptexinfo=15`; they only make the PDF reproducible.

## Form fields

The fields behind the login are not public. The values below cover what
the guidelines list; paste each where the form asks for it.

| Field | Value |
|---|---|
| Article type | `Manuscript` (regular paper; no special issue) |
| Title | `Exact global bounds for minimum central circles with prescribed integer radii` |
| Author | Maurizio Falconi, sole and corresponding author |
| Affiliation | unaffiliated; city and country: `Parma, Italy` |
| ORCID | yours, if you have one |
| Abstract | Paste [`../arxiv_p1_v5/ABSTRACT.txt`](../arxiv_p1_v5/ABSTRACT.txt) (about 210 words by a plain count; the journal asks for 150 to 250). Replace the TeX marks if the box does not accept them. |
| Keywords | `global optimization; circle packing; computer-assisted proof; branch and bound; exact rational arithmetic; Monge matrices` |
| MSC 2020 (printed in the manuscript) | `90C26, 90C57, 52C15, 52C26, 65G30, 68V05` |
| Funding | `No funding was received for conducting this study.` |
| Competing interests | `The author has no relevant financial or non-financial interests to disclose.` |
| Data availability | `The certificates and verifiers are in the repository https://github.com/falker47/ringmin at tag paper-i-jogo-r3; the original linear certificate is archived at https://doi.org/10.5281/zenodo.22849826. Section 10 of the manuscript gives the commands.` |
| Preprint | `arXiv:2607.28654 (DOI 10.48550/arXiv.2607.28654)`, with the licence shown on the arXiv record |
| Suggested reviewers | optional; see [`SUGGESTED_REVIEWERS.md`](SUGGESTED_REVIEWERS.md). The guidelines ask for an institutional e-mail or a link that identifies each person. |
| Cover letter | [`COVER_LETTER.md`](COVER_LETTER.md) |
| Submitted or published elsewhere? | No. |

## What is not checked here

The form behind the login. The build of Editorial Manager (TeX Live 2018).
Whether the local `sn-jnl.cls` and `sn-mathphys-num.bst` equal the files of
Springer's package of December 2024, which was not downloaded; the page is
<https://www.springernature.com/gp/authors/campaigns/latex-author-support>.
Font embedding in the six figures. Sources and dates:
[editor-facing report](../../ops/TASK-20261201__final_delivery/reviews/EDITOR_P1.md).
