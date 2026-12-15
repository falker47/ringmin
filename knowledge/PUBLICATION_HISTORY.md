# Publication History

This thematic ledger owns the separation between the historical arXiv-v1
record, the current public corrective v2, and active post-publication knowledge.

## Current public finite-paper record

The current finite-paper record is
[arXiv:2607.28654](https://arxiv.org/abs/2607.28654). The official arXiv
notification received on 2026-09-16 states that replacement submission
`submit/8082087` has been made public. The announced corrective v2 is dated
2026-09-15 10:14:17 GMT, has 12 pages and 2 figures, preserves the finite
certified results, corrects the superseded v1 asymptotic conjectures, clarifies
floating-circle quantifiers and cites the standalone sequel
`arXiv:2609.13630`.

The original v1 dated 2026-06-25 remains historical publication provenance and
must not be silently rewritten. Public HTTP mirrors or cached arXiv views may
lag the official replacement notification; a stale v1 page is not by itself
evidence that the replacement was rolled back.

## Current two-manuscript architecture, 2026-09-16

**Status:** both manuscripts now have public arXiv records.

- [Standalone asymptotic sequel](../paper_assets/asymptotic_sequel/README.md),
  [arXiv:2609.13630](https://arxiv.org/abs/2609.13630):
  *Minimum central circles: an effective characterization of the global
  asymptotic constant*. It presents the angular-to-line reduction, existence,
  effective balanced-word LP characterization, full geometric recovery and
  explicit endpoints. Historical finite algorithms and tables are cited only.
- [Conservative corrective v2](../paper_assets/v1_correction/README.md),
  [arXiv:2607.28654](https://arxiv.org/abs/2607.28654):
  *Arranging circles of radii 1,2,...,n around a central circle: a Supnick TSP
  and certified finite optima*. It preserves the finite core, explicitly
  retracts the superseded asymptotic conjectures, distinguishes existential
  floating placements from universal claims, and cites the standalone sequel.
  Publication state: `ARXIV_V2_PUBLISHED`.

The historical [publication-architecture dossier](../ops/TASK-20260911__publication_architecture/TASK_STATUS.md),
[overlap/policy audit](../ops/TASK-20260911__publication_architecture/POLICY_AND_OVERLAP.md)
and [corrective finalization dossier](../ops/TASK-20260915__finalize_corrective_v2/TASK_STATUS.md)
record the state and checks at the time those tasks completed. They are not
retroactively rewritten merely because arXiv later made the replacement public.

The old nine-page replacement candidate remains historical provenance and is
not the recommended source for any future publication.

## Journal manuscripts and replacement packages, 2026-12-01

**Status:** the Paper II replacement is public as arXiv:2609.13630v5,
compared with its package on 2026-12-15 (see below); v4, read on
2026-12-02, was public before it. The Paper I replacement is public as
arXiv:2607.28654v5, read on 2026-12-11, with the cross-list `math.OC`
read on 2026-12-15 (see below). On 2026-12-15 Paper I was submitted to
the Journal of Global Optimization and Paper II, by the author's report,
to the SIAM Journal on Discrete Mathematics (see below). No manuscript
number of a journal is recorded in this repository.

| Paper | Public arXiv record on 2026-12-02 | Prepared manuscript | Target journal | Release tag |
|---|---|---|---|---|
| I | [arXiv:2607.28654v4](https://arxiv.org/abs/2607.28654v4), *Minimum central circles: chain order, seam obstructions, and exact finite certification* | [`paper_assets/journal_p1_jogo/`](../paper_assets/journal_p1_jogo/MATH_DIFF.md), *Exact global bounds for minimum central circles with prescribed integer radii* | Journal of Global Optimization | `paper-i-jogo-r3` for revision 3 of 2026-12-09; `paper-i-jogo-r2` names revision 2 |
| II | [arXiv:2609.13630v4](https://arxiv.org/abs/2609.13630v4), *The minimum central circle for prescribed radius profiles* | [`paper_assets/journal_p2_sidma/`](../paper_assets/journal_p2_sidma/MATH_DIFF.md), *The minimum central circle for prescribed radius profiles* | SIAM Journal on Discrete Mathematics | `paper-ii-sidma-r4` |

The sources of the two public versions are in
[`paper_assets/arxiv_replacements/`](../paper_assets/arxiv_replacements/README.md).
The four upload packages and the record of the author's uploads are in
[`submission/`](../submission/AUTHOR_ACTIONS_IT.md). Paper I cited Paper II
as arXiv:2609.13630v4 through revision 2 and cites v5 from revision 3, so
the Paper II replacements went first.

**Paper II, v4 public.** The arXiv abstract page read on 2026-12-02 lists
`[v4] Tue, 1 Dec 2026 18:34:40 UTC (835 KB)` as the latest version, under
the number the Paper I manuscript cites. Its title, abstract, comments,
categories (`math.MG`, cross-list `cs.CG`), MSC classes and three ancillary
files are those of [`submission/arxiv_p2_v4/`](../submission/arxiv_p2_v4/SUBMIT_HERE.md).
The earlier title, *Minimum central circles: an effective characterization
of the global asymptotic constant*, stays on v1 to v3. The PDF that arXiv
compiled has 14 pages and the same extracted text as the package PDF, apart
from arXiv's stamp on the first page
([evidence](../ops/TASK-20261201__final_delivery/EVIDENCE.md)).

**Paper II, v5 submitted on 2026-12-05, listed on 2026-12-09.** On 2026-12-05 the
replacement of 2609.13630 was submitted from the author's account with
the tarball of [`submission/arxiv_p2_v5/`](../submission/arxiv_p2_v5/SUBMIT_HERE.md)
alone (arXiv identifier of the submission `submit/8480306`, status
“submitted”). Title, authors, abstract, categories, MSC classes and the
license are those of v4; the comments are those of `COMMENTS.txt`. The
preview PDF that arXiv compiled has 14 pages and the same text as the
package PDF apart from arXiv's stamp, and arXiv lists the three ancillary
files ([evidence](../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md)).
The arXiv abstract page read on 2026-12-09 lists
`[v5] Sat, 5 Dec 2026 12:46:29 UTC` as the latest version, under the same
title. The PDF, the ancillary files and the other metadata of v5 were not
compared with the package in that reading
([log](../ops/TASK-20261209__paper_i_jogo_r3/TASK_LOG.md)).

**Paper II, v5 public, compared on 2026-12-15.** The arXiv API and the
abstract page give v5, dated 2026-12-05 12:46:29 UTC, as the latest
version. Title, author, abstract, comments, MSC classes, categories
(`math.MG`, cross-list `cs.CG`) and license are those of
[`submission/arxiv_p2_v5/`](../submission/arxiv_p2_v5/SUBMIT_HERE.md),
field by field; the API writes the `\mu` and `\pi` of the abstract as
characters. The public PDF has 14 pages with the content streams, fonts,
figures, links and extracted text of the package PDF; arXiv adds its stamp
with a link on page 1 and its metadata. The ancillary files `README.txt`,
`s1_support.zip` and `supplement.pdf` are byte-identical to those of the
package tarball, and the source archive holds its 15 files, with
`00README.json` written again by arXiv with other spacing
([evidence](../ops/TASK-20261215__paper_ii_arxiv_v5_public/EVIDENCE.md)).

**Paper I, revision 3 (2026-12-09).** The prepared manuscript proves the
tour theorem it uses in a new Appendix D, under the four-point condition
on distinct indices; Remark 5.3 says what a reader can rerun (the interval
certificate for `k <= 5000`, now in `research/seam_onset_certificate/`) and
names the notes with the proof for every `k` as outside the paper; a new
Section 6.6 says how the endpoints were found and what the computation
costs; Appendix A uses theorem and lemma environments; the companion is
cited as arXiv:2609.13630v5. No theorem statement, hypothesis, table body
or constant changes
([comparison](../paper_assets/journal_p1_jogo/MATH_DIFF.md#revision-3-december-2026),
[evidence](../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md)). Both Paper I
packages are rebuilt from these sources. The annotated tag
`paper-i-jogo-r3` exists on the remote since 2026-12-09, on commit
`55d16bf` of `main`. The two Paper I packages built from a clean clone of
the tag are byte-identical to the tracked ones: ten files, ten equal
SHA-256 digests, on the machine that built the tracked ones
([evidence](../ops/TASK-20261209__paper_i_r3_tag_rebuild/EVIDENCE.md)).

**Paper I, v5 submitted on 2026-12-10, public on 2026-12-11.** The
replacement of 2607.28654 was submitted from the author's account with the
tarball of [`submission/arxiv_p1_v5/`](../submission/arxiv_p1_v5/SUBMIT_HERE.md)
alone (arXiv identifier of the submission `submit/8505486`; the arXiv
receipt scheduled the announcement for 2026-12-11 01:00 UTC). arXiv
compiled it with TeX Live 2025 into 31 pages; every page content stream
and every embedded font program of the package PDF was byte-identical in
arXiv's preview PDF. The comments are `COMMENTS.txt` shortened from 459 to
353 characters, because arXiv accepts at most 400: the sentence giving the
earlier title was removed, by the author's choice
([evidence](../ops/TASK-20261210__paper_i_arxiv_v5_submission/EVIDENCE.md)).

The arXiv API and the abstract page read on 2026-12-11 give
`[v5] Thu, 10 Dec 2026 09:02:01 UTC (99 KB)` as the latest version, and
the cs.CG listing of Friday 11 December 2026 has the record among its
replacements. Title, author, abstract, comments, MSC classes, the primary
category `cs.CG` and the license are those of the package, field by field;
the record has no journal reference, DOI or report number. The earlier
titles stay on the earlier versions: *Arranging circles of radii 1,2,...,n
around a central circle: a Supnick TSP and certified finite optima* on v1
and v2, *Minimum central circles: chain order, seam obstructions, and
exact finite certification* on v3 and v4.

The public PDF (643327 bytes, SHA-256 `d972f120…6f49`) has 31 pages. On
each of them the content streams, font dictionaries, font programs,
figures and links are those of the package PDF, and the outline is the
same. arXiv adds its stamp `arXiv:2607.28654v5 [cs.CG] 10 Dec 2026` with a
link on the first page, and XMP metadata. It also changes 18 of the 44
ToUnicode maps, which only affect copied or searched text: 16 gain one to
four entries; those of the two extension fonts gain 143 and give standard
code points to 20 delimiter pieces that the package PDF maps to
private-use ones. The text extracted from the public PDF is therefore
that of the package PDF plus 145 characters on 14 pages (large operators,
delimiters, radical signs). The submission task had read one of the 18
maps and described them all as having a few more entries. No page was
rendered and compared pixel by pixel; the source and the HTML version
that arXiv serves for v5 were not compared with the package. The
cross-list `math.OC` chosen by the author was requested on 2026-12-11
from the author's account (`submit/8513069`, status “submitted”); the
public record read that day listed `cs.CG` alone
([evidence](../ops/TASK-20261211__paper_i_arxiv_v5_public/EVIDENCE.md)).

**Paper I, cross-list `math.OC` public, read on 2026-12-15.** The arXiv
API and the abstract page give `cs.CG` as the primary category and
`math.OC` (Optimization and Control) as a cross-list, and the math.OC
listing of Monday 14 December 2026 has the record as a cross-list from
`cs.CG`. The cross-list made no new version: v5, dated 2026-12-10
09:02:01 UTC, is still the latest, with the title, author, abstract,
comments and MSC classes of the package
([evidence](../ops/TASK-20261215__paper_i_crosslist_jogo_submission/EVIDENCE.md)).

**Paper I, submitted to the Journal of Global Optimization on
2026-12-15.** The submission was approved in Editorial Manager from the
author's account at about 15:47 local time (UTC+1). The author's list of
submissions being processed shows it with a manuscript number, the
initial date submitted 15 Dec 2026 and the status “New Submission”. The
items are ten files with the names and, to 0.1 KB, the sizes of files of
[`submission/p1_jogo/latex_source.zip`](../submission/p1_jogo/latex_source.zip)
(`main.tex`, `Fig1.pdf` to `Fig6.pdf`, `sn-jnl.cls`,
`sn-mathphys-num.bst`, `references.bib`), and a link to the tag
`paper-i-jogo-r3` as supporting data. The PDF that Editorial Manager
built from them has 33 pages: its cover page with the title, article
type, keywords, author and abstract of the form; the 31 pages of the
package `main.pdf`, each with the same lines of extracted text (spaces
within a line aside), page size and number of embedded figures; and one
page with the link. The author-compiled `main.pdf` is not among the
items: Editorial Manager could not process it, so it was removed and the
PDF built again before the approval. Not compared: the uploaded files
byte by byte, the rendered pages, what the figures draw. Not read: the
fields of the form that the cover page does not print, any message of
the journal
([evidence](../ops/TASK-20261215__paper_i_crosslist_jogo_submission/EVIDENCE.md)).

**Paper II, submitted to the SIAM Journal on Discrete Mathematics on
2026-12-15.** The author reports the submission of the manuscript of the
tag `paper-ii-sidma-r4`, made from the author's account at 15:53 local
time (UTC+1). At 11:23 that morning, before the submission, the draft in
the author's account held seven files: `main.pdf`, `supplement.pdf`,
`s1_support.zip` and `SMindex.html`, each with the SHA-256 that
[`submission/SHA256SUMS`](../submission/SHA256SUMS) gives for the file of
`p2_sidma/`; the PDFs of arXiv:2609.13630v3 and arXiv:2607.28654v4, each
with the SHA-256 of the file that arXiv served that morning; and a cover
letter made from
[`COVER_LETTER.md`](../submission/p2_sidma/COVER_LETTER.md), whose PDF is
not in this repository. Not verified: that the files were still these
when the author submitted, the status of the submission on the journal's
site, the fields of the form, any message of the journal
([evidence](../ops/TASK-20261215__paper_ii_sidma_submission/EVIDENCE.md)).

`arxiv_p2_v4/` is built from `paper-ii-sidma-r2`, and so were the Paper I
packages until revision 3 (from `paper-i-jogo-r2`);
the public arXiv:2609.13630v4 keeps the text of `paper-ii-sidma-r2`.
Revision 3 of Paper II changed the last sentence of the Acknowledgment to
the statement that SIAM's policy on artificial intelligence asks for.
Revision 4 writes out steps that the proofs of Section 5 left implicit and
adds an example to Remark 5.5; no statement changes
([comparison](../paper_assets/journal_p2_sidma/MATH_DIFF.md)). The SIDMA
package and the arXiv package
[`submission/arxiv_p2_v5/`](../submission/arxiv_p2_v5/SUBMIT_HERE.md) are
both built from `paper-ii-sidma-r4`, so that v5 and the journal manuscript
carry the same article
([evidence](../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md)). Tags
named `-r1` existed for a few hours on 2026-12-01 and were deleted.

The public versions are not rewritten by this. Each `MATH_DIFF.md` lists
what the prepared manuscript changes; the
[task evidence](../ops/TASK-20261201__final_delivery/EVIDENCE.md) records
the reviews and checks behind it.

## Finite journal preparation after bracket acceptance

The arXiv v2 source is now frozen as the public correction. Journal development
must happen in a separate manuscript rather than by editing the public-v2
artifact in place.

A strict internal mock-referee pass is recorded under
[`ops/TASK-20260916__journal_readiness/`](../ops/TASK-20260916__journal_readiness/REFEREE_REPORT.md).
The working primary target is **Discrete & Computational Geometry** because its
scope explicitly includes packing/configurations, geometric algorithms and
geometrically flavored combinatorial optimization. That dated report identified
two substantive blockers and remains unchanged historical evidence.

The numerical blocker is now closed for the finite bracket claim by the
[accepted exact route](CERTIFICATION.md#independent-exact-arithmetic-global-brackets),
with the historical float64 limitations preserved. The user supplied accepted
baseline `6c16af422d1cb38641c62d43b6e0e547921b9ba9` and identified the
publication-quality seam package as accepted on 2026-09-19. The first complete
[standalone DCG working manuscript](../paper_assets/journal_dcg/README.md)
now incorporates that proof and the exact finite route. It remains separate
from public v2 and the asymptotic sequel. Its
[source map](../paper_assets/journal_dcg/SOURCE_MAP.md) and
[local evidence](../ops/TASK-20260919__finite_journal_manuscript/EVIDENCE.md)
distinguish accepted source claims from transposition and reproduction.
The pre-submission snapshot was archived as `v1.1.0-dcg-presubmission`,
commit `80919666c3c54f8ce20cf66c456d413f6a2c075f`, under version DOI
[10.5281/zenodo.22849826](https://doi.org/10.5281/zenodo.22849826); the
[persisted archival evidence](../ops/TASK-20260926__archive_evidence_integration/EVIDENCE.md)
records its provenance. The Registry read on 2026-09-28 confirms the later
`b1480803749e08197bce37442f0953c550e2a5e4` baseline as accepted. That baseline
and the subsequent editorial reconciliation are outside the frozen deposit.
The new reconciliation requires its own independent review. The manuscript
has not been submitted to DCG or received journal peer review; repository
acceptance and archival publication do not imply either.

Historical venue and compliance planning is recorded in
[`VENUE_AND_SUBMISSION_PLAN.md`](../ops/TASK-20260916__journal_readiness/VENUE_AND_SUBMISSION_PLAN.md).

## Superseded replacement strategy, 2026-09-11

**Status:** `EDITORIALLY_SUPERSEDED`. Its technical audit remains historical
evidence; this artifact is no longer a recommended upload or current candidate.
Its source, PDF, original source-only bundle and build evidence are preserved.

The source/PDF and reproducible build manifest are in
[`paper_assets/v2/`](../paper_assets/v2/README.md). The effective global
asymptotic theorem is central; its mathematical status remains owned by
[`GLOBAL_BOUNDS_ASYMPTOTICS.md`](GLOBAL_BOUNDS_ASYMPTOTICS.md), while the
fixed-order and finite-certificate owners retain their separate scopes.
The historical [final review packet](../ops/GOAL-20260911__conclude_study/FINAL_REVIEW_PACKET.md)
identifies the source supplement, claims, dependencies, checks and final
containing commit.

## Navigation by epistemic role

- The stable model reformulation is owned by
  [`DEFINITIONS.md`](DEFINITIONS.md).
- Published chain theory and later fixed-order results are owned by
  [`FIXED_ORDER_THEORY.md`](FIXED_ORDER_THEORY.md).
- The current status of the paper's heuristic and asymptotic statements is
  owned by [`GLOBAL_BOUNDS_ASYMPTOTICS.md`](GLOBAL_BOUNDS_ASYMPTOTICS.md).
- Published finite claims and their current evidence-chain limitations are
  owned by [`CERTIFICATION.md`](CERTIFICATION.md).

Historical v1 wording controls only what v1 said. The public corrective v2
controls the current finite-paper arXiv record. For post-v2 mathematical detail,
the owning thematic ledgers and proof notes remain the active repository source
until a journal manuscript freezes its own exact scope.
