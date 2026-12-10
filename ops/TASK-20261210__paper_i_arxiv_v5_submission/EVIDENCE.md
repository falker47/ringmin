# Evidence

## Environment

```text
repository_head=de34765 (clean clone of main)
platform=Linux 6.18 (x86_64) for the local checks; arXiv's submission system
  through the author's browser for the upload and the preview PDF
python=3.13.18, pypdf 6.17.0, poppler pdftotext 24.02.0, Node 22.23.5
local_tex=TeX Live 2023/Debian, pdfTeX 1.40.25 (second distribution only)
arxiv_tex=TeX Live 2025, pdfTeX 1.40.28 (from arXiv's compilation log)
dependency_source=not applicable (no package code run)
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The replacement of 2607.28654 is submitted as `submit/8505486`, status "submitted", announcement scheduled 2026-12-11 01:00 UTC | engineering fact | account page after Submit; arXiv receipt e-mail | yes, arXiv's own records | not yet public; the version number is not observed |
| The upload is the tracked tarball and nothing else | engineering fact | tarball SHA-256 equal to `SHA256SUMS` before upload; arXiv lists exactly its ten files | no | the digest of what arXiv stored is not observable |
| arXiv compiled it without error into 31 pages | engineering fact | compilation log | yes | none |
| arXiv's PDF renders the pages of `main.pdf` | engineering fact | all 31 page content streams and all 39 font programs byte-identical after inflation | yes (arXiv's build, own fingerprint script) | fingerprints are 48-bit SHA-256 prefixes; streams not matched are listed below |
| Title, abstract, MSC classes are those of the package; comments are the 353-character text the author chose | engineering fact | digests of the form fields against the files; receipt | yes (receipt) | receipt read by eye against the fields |
| The tarball also builds with TeX Live 2023 to 31 pages and the same text | engineering fact | local build, normalised text comparison | no | page content differs at byte level; display (A.5) spaced differently |

## Commands and checks

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `sha256sum submission/arxiv_p1_v5/arxiv_p1_v5_source.tar.gz submission/arxiv_p1_v5/main.pdf` against `submission/SHA256SUMS` | `b805bd7c…8735` and `4307f863…bbf4`, both equal | the files uploaded and compared are the tracked ones | |
| `curl https://arxiv.org/abs/2607.28654v5`, arXiv API `id_list=2607.28654` (00:29) | 404; latest `2607.28654v4` | no replacement public before this task | a pending submission |
| three passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex` on the extracted tarball, TeX Live 2023 | exit 0 ×3; 31 pages | the source builds on a second distribution | arXiv's distribution |
| [`checks/compare_pdf_text.py`](checks/compare_pdf_text.py) `main.pdf` vs the TeX Live 2023 PDF | `RESULT: EQUAL`; 53322 normalised characters each; page 27 same characters in another order | text per page after removing whitespace and bullet glyphs | layout; byte-level content |
| page renderings at 60 dpi, pixel difference | pages 2, 15, 20, 21, 22, 24, 31 differ; 15 and 21 inspected side by side | where the TeX Live 2023 build looks different | |
| [`checks/pdf_stream_fingerprints.py`](checks/pdf_stream_fingerprints.py) `main.pdf` | 154 streams; output digest `35d8a7de…e685` | the reference fingerprints | |
| [`checks/compare_streams_browser.js`](checks/compare_streams_browser.js) under Node 22 on `main.pdf` and on the TeX Live 2023 PDF | 154/154 common; 112 common, 31 page streams missing | the browser script reproduces the Python algorithm | |
| the same script in the arXiv page on the preview PDF (642099 bytes, fetched from `/submit/8505486/view`) | 160 streams; 127 common; `pageContentsMissing: []`; 27 reference and 33 arXiv streams unmatched | arXiv's PDF has every page content stream of `main.pdf` | |
| `pypdf` classification of the 27 unmatched reference streams | 8 object streams, 1 cross-reference stream, 18 ToUnicode CMaps; no page content, font program or figure stream | what differs | |
| arXiv streams of 2, 3, 51, 259, 723 bytes and one of 2057, decoded in the page | `q`, `Q`, `/ArXivWatermark Do`, the stamp text in font `EF1`, its ToUnicode map; the cmsy7 ToUnicode map | arXiv's additions | the 18 CMaps one by one (one inspected); two arXiv streams of 3704 and 5556 bytes and the 8 structural ones not decoded |
| cmsy7 ToUnicode map: arXiv vs package (object 852) | identical except one more entry, `<37> <21A6>` (↦) | nature of the CMap differences | the other 17 |
| SHA-256 prefix of each metadata field, read back in the page, against the package files | title, abstract (1444 chars), MSC (40) equal; comments 353 chars equal to the chosen text; report, journal ref, DOI, ACM empty | the submitted form | |
| arXiv receipt e-mail (`2026-12-10T09:02:03Z`) | title, author, `cs.CG`, comments, MSC, license as above; "Date (revised v5): Thu, 10 Dec 2026 04:02:01 EST (99kb)" | arXiv's record of the submission | the public version |
| account page after the "Cross" click | `submit/8505486` still "submitted" | that the cross-list attempt left the submission unchanged | |

The preview PDF was not saved outside the browser; its fingerprints were
compared inside the page. The digests above are truncated for reading;
the full ones were printed by the commands.

## Artifact and provenance checks

- artifact path: `submission/arxiv_p1_v5/arxiv_p1_v5_source.tar.gz`,
  `submission/arxiv_p1_v5/main.pdf` (read only)
- generating source/command: built from `paper-i-jogo-r3` in
  `TASK-20261209__paper_i_r3_tag_rebuild`; not rebuilt here
- schema/hash: equal to `submission/SHA256SUMS`
- independent verifier: arXiv's compilation
- reproducibility limitation: the arXiv preview PDF is behind the
  author's login until the announcement

## Failed checks and negative evidence

- `COMMENTS.txt` (459 characters) was refused by arXiv; the Paper II
  package had been held to the same limit, this one had not
- loading pdf.js from a CDN into the arXiv page was refused by the
  session's safeguards; replaced by the stream comparison above
- arXiv has no cross-list form while a replacement of the same paper is
  pending

## Final diff inspection

- `git status --short`: the five changed files and this folder, nothing
  else
- complete `git diff` inspected: yes
- untracked additions inspected directly: yes, the files of this
  folder read in full (six)
- direct whitespace check for untracked additions:
  `git diff --no-index --check /dev/null <file>` on each, no output
- `git diff --check`: no output
- protected paths unexpectedly changed: none; `sha256sum -c SHA256SUMS`
  in `submission/`, 23 lines OK
- generated files unexpectedly changed: none

## Residual uncertainty

The public v5 and its PDF with the final stamp are not observed. 33 arXiv
streams are classified by size and partial decoding, not one by one; none
of them is a page content stream or a font program of the package, since
those are all matched. The JOGO build by Editorial Manager is not covered.
