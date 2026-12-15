# Evidence

## Environment

```text
repository_head=407a607 (main, equal to origin/main at startup)
platform=Windows 11 (x86_64), Git Bash; arXiv's public pages over HTTPS, no login
python=3.14.3, pypdf 6.14.2, pdftotext (Xpdf) 4.00, curl
dependency_source=not applicable (no package code run)
task_mode=STRICT
```

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The latest public version of 2609.13630 is v5, dated 2026-12-05 12:46:29 UTC, 835 KB | engineering fact | arXiv API; abstract page; `/abs/2609.13630v6` answers 404 | yes, arXiv's own records | read on 2026-12-15 at 10:07 UTC |
| Title, author, abstract, comments, MSC classes, categories (`math.MG`, cross-list `cs.CG`) and license are those of the package; no journal reference, DOI, report number or ACM class | engineering fact | [`checks/compare_public_metadata.py`](checks/compare_public_metadata.py): every field equal as a string on the abstract page, the license as the one license link of that page; on the API, the abstract with `\mu` and `\pi` written as characters and the two categories as a list | yes (arXiv's record against the tracked files) | the license is read as the link of the abstract page |
| The public PDF has the 14 pages of `main.pdf`: same content streams, font dictionaries, font programs, ToUnicode maps, figures, page boxes, links and outline | engineering fact | [`compare_public_pdf.py`](../TASK-20261211__paper_i_arxiv_v5_public/checks/compare_public_pdf.py) of the Paper I task, part 2: 14 of 14 pages on each comparison | yes (arXiv's build; the script shares no code with the build) | objects compared, not rendered pixels; streams by SHA-256 |
| arXiv's additions are the stamp `arXiv:2609.13630v5 [math.MG] 5 Dec 2026` with a link on page 1, XMP metadata and document information | engineering fact | parts 1 and 2 of the same script: 13 unmatched public streams, all accounted for | yes | none |
| The text extracted from the public PDF is that of `main.pdf` on all 14 pages, plus the stamp | engineering fact | part 3 | no (one extractor, Xpdf) | none |
| The ancillary files `README.txt`, `s1_support.zip` and `supplement.pdf` are byte-identical to the members under `anc/` of the package tarball | engineering fact | SHA-256 of the three files served under `/src/2609.13630v5/anc/` | yes | none |
| The source archive holds the 15 files of the package tarball: 14 byte-identical, `00README.json` the same JSON value with other spacing | engineering fact | [`checks/compare_source_archive.py`](checks/compare_source_archive.py) | yes | the archive itself has another digest than the tarball, as arXiv repacks it |

## Commands and checks

All run in this task. `DL` is a folder outside the repository with the
files fetched from arXiv; `PKG` is `submission/arxiv_p2_v5`.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `sha256sum -c SHA256SUMS` in `submission/` | 23 lines OK | the reference is the tracked package | |
| `curl https://export.arxiv.org/api/query?id_list=2609.13630` | 200; one entry, `http://arxiv.org/abs/2609.13630v5`, updated `2026-12-05T12:46:29Z`, categories `math.MG`, `cs.CG` | the latest version | |
| `curl https://arxiv.org/abs/2609.13630v5`, `…/abs/2609.13630`, `…/abs/2609.13630v6` | 200, 200, 404; the first two equal once `2609.13630v5` is written `2609.13630` in both | v5 is the latest and the default | |
| abstract page, submission history | `[v1] Sat, 12 Sep 2026 00:43:54 UTC (11 KB)`, `[v2] Mon, 9 Nov 2026 13:04:19 UTC (769 KB)`, `[v3] Wed, 11 Nov 2026 18:18:35 UTC (769 KB)`, `[v4] Tue, 1 Dec 2026 18:34:40 UTC (835 KB)`, `[v5] Sat, 5 Dec 2026 12:46:29 UTC (835 KB)` | the date of v5 | |
| `python -I -X utf8 checks/compare_public_metadata.py DL/api.xml DL/abs_v5.html PKG` | exit 0, `RESULT: ALL EQUAL`: title 57 characters, comments 398, MSC 33, author, primary category, on the API and on the page; abstract 1315 on the page; on the API 1296, equal to the package abstract with `\mu` and `\pi` as characters; categories `math.MG; cs.CG` on the API, subjects “Metric Geometry (math.MG); Computational Geometry (cs.CG)” on the page; one license link, `http://arxiv.org/licenses/nonexclusive-distrib/1.0/`, equal to the expected one; journal reference, DOI, report number, ACM class absent | the public metadata against `ABSTRACT.txt`, `COMMENTS.txt` and the values of `SUBMIT_HERE.md` | fields arXiv does not publish |
| `curl -L https://arxiv.org/pdf/2609.13630v5` | 200, `application/pdf`, 435772 bytes, SHA-256 `4125c2f5454d96ea306a2efd4f40e55cabfaa376a0963eae72894408560ba344`, `Last-Modified: Tue, 08 Dec 2026 02:20:57 GMT`; `…/pdf/2609.13630` gives the same digest | the file compared below | |
| `python -I -X utf8 ../TASK-20261211__paper_i_arxiv_v5_public/checks/compare_public_pdf.py PKG/main.pdf DL/public_v5.pdf "arXiv:2609.13630v5 [math.MG] 5 Dec 2026"` | exit 0, `RESULT: PASS`; details in the three rows below | | |
| part 1, raw streams | reference 92, public 99, common 86. Only in the reference, 6: 5 `ObjStm`, 1 `XRef`. Only in the public file, 13: 5 `ObjStm`, 1 `XRef`, 1 ToUnicode map (the stamp's font), 1 `Metadata/XML` (1592 bytes), 1 `XObject/Form` (259, the stamp), 1 `CIDFontType0C` (3464, the stamp's font), three untyped of 2, 3 and 51 bytes (`q`, `Q`, `/ArXivWatermark Do`) | every stream of arXiv's file that is not in the package is accounted for | the object streams are not opened here; part 2 reads the objects they hold |
| part 2, object model | 14 pages each. Page boxes, content streams, font dictionaries, ToUnicode, XObjects, other entries, links: 14 of 14 pages each. Font programs: 26 in page resources and 31 with those of the figures in the reference; 26 and 32 in the public file; none of the reference missing; the one more is `NimbusRoman-Regular`, the stamp's. Page 1 only: three more content streams, the form `/ArXivWatermark` with its fonts, one link to `https://arxiv.org/abs/2609.13630v5`. ToUnicode maps: 31 of 31 identical in bytes. Outline: 13 titles, equal. Document information: creator and producer changed, the empty `Keywords` and `Subject` dropped, `DOI`, `License` and `arXivID` added | the objects that draw each page are those of the package PDF | pixels |
| part 3, text | stamp found on page 1; 33026 characters in the reference, 33061 in the public file (35 are the stamp); 14 pages identical; none reordered, none failing | what a reader copies or searches | |
| `curl https://arxiv.org/src/2609.13630v5/anc/README.txt`, `…/s1_support.zip`, `…/supplement.pdf` | 200 each; 643, 405651 and 390270 bytes; SHA-256 `90d4a3e9…b003`, `6e083d0e…fd33d`, `72bc7c9c…eea0` | the ancillary files a reader downloads | |
| `curl -L https://arxiv.org/e-print/2609.13630v5` | 200, `application/gzip`, 855183 bytes, SHA-256 `c82a7fda16a38f76c305d3c891d9b450707cf70f735b58a716ef6198214377a3` | the source archive compared below | |
| `python -I -X utf8 checks/compare_source_archive.py PKG/arxiv_p2_v5_source.tar.gz DL/eprint_v5 DL/anc_README.txt DL/anc_s1_support.zip DL/anc_supplement.pdf` | exit 0, `RESULT: ALL EQUAL`: 15 files on each side; 14 `EQUAL`; `00README.json` `SAME JSON`; the three ancillary files matched to `anc/README.txt`, `anc/s1_support.zip`, `anc/supplement.pdf` | the source and the ancillary files against the tarball | |
| `sha256sum` of `anc/s1_support.zip` and `anc/supplement.pdf` against `submission/SHA256SUMS` | `s1_support.zip` equals `p2_sidma/s1_support.zip`; `supplement.pdf` equals `arxiv_p2_v5/supplement.pdf` and `arxiv_p2_v4/supplement.pdf` | the archive for SIDMA is the one on arXiv | `p2_sidma/supplement.pdf` is another build of the same source and has another digest |
| control: `compare_public_pdf.py PKG/main.pdf PKG/main.pdf` | exit 0; 92 of 92 streams; 14 pages identical text | the script passes an identical file | |
| control: the same with the two arguments swapped | exit 1; page 1 fails on content, font dictionaries, ToUnicode, XObjects, links; one font program missing | the script sees the stamp | |
| control: `compare_public_pdf.py submission/arxiv_p2_v4/main.pdf DL/public_v5.pdf` | exit 1; content 8 of 14 pages; pages 9 to 14 fail | the script fails the earlier version | |
| control: `compare_public_metadata.py` with the API answer for 2607.28654 in place of `DL/api.xml` | exit 1; id, title, primary category and categories `DIFFERENT` | the script fails another record | |
| control: `compare_source_archive.py` on the tarball against itself | exit 0, `ALL EQUAL` | | |
| control: `compare_source_archive.py submission/arxiv_p2_v4/arxiv_p2_v4_source.tar.gz DL/eprint_v5 DL/anc_README.txt` | exit 1; `anc/README.txt`, `main.tex`, `sections/rate.tex` `DIFFERENT`; the ancillary file `NO MATCH` | the script fails the earlier version | |
| `curl https://arxiv.org/list/math.MG/new` | “Showing new listings for Tuesday, 15 December 2026”; 2609.13630 not in it | nothing about v5: the record is not in the listing of the day | the listing in which v5 was announced |

The public files and the saved arXiv answers are not added to the
repository: they are arXiv's own files, identified above by their digests.

## Artifact and provenance checks

- artifact path: `submission/arxiv_p2_v5/arxiv_p2_v5_source.tar.gz`,
  `submission/arxiv_p2_v5/main.pdf` (read only)
- generating source/command: built at `paper-ii-sidma-r4` in
  `TASK-20261205__paper_ii_r4_arxiv_v5`; not rebuilt here
- input/version: arXiv:2609.13630v5 as served on 2026-12-15
- generation commit: not applicable
- schema/hash: package files equal to `submission/SHA256SUMS`; public PDF
  `4125c2f5454d96ea306a2efd4f40e55cabfaa376a0963eae72894408560ba344`;
  public source archive
  `c82a7fda16a38f76c305d3c891d9b450707cf70f735b58a716ef6198214377a3`
- independent verifier: arXiv's compilation and records
- reproducibility limitation: arXiv may rebuild a PDF or repack a source
  archive, so the digests hold for the files served on this date

## Failed checks and negative evidence

- the first metadata comparison stopped on a `UnicodeEncodeError`: the
  console of this machine cannot print `μ`. Run again with `-X utf8`
- it reported the abstract of the API as different, 1296 characters
  against 1315. The API writes `\mu` and `\pi` as characters; the
  abstract page gives the stored string, equal to the package
- the first source comparison reported `00README.json` as different. The
  two files are the same JSON value; arXiv writes it with other spacing
- no renderer on this machine: no pixel comparison

## Final diff inspection

- `git status --short`: the three changed files and this folder, nothing
  else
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
draws them. The HTML version that arXiv serves for v5 was not compared
with the package. The day of the announcement is not read from a listing.
The hosted CI runs of `407a607` were not read.
