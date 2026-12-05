# Current status

```text
repository=falker47/ringmin
task=TASK-20261205__paper_ii_r4_arxiv_v5
mode=STRICT
state=READY_FOR_REVIEW
integration=PR #34 merged into main (merge commit 7bbb774)
release_tags=paper-ii-sidma-r4, paper-i-jogo-r2
arxiv_public=2607.28654v4, 2609.13630v4
arxiv_submitted=replacement of 2609.13630 (submit/8480306), awaiting announcement
observed_on=2026-12-05
```

## Current task and scope

Revision 4 of the Paper II manuscript for the SIAM Journal on Discrete
Mathematics, and the replacement of arXiv:2609.13630 v4 by v5 built from
the same tag, so that the journal manuscript and the arXiv version carry
the same article. The [dossier](ops/TASK-20261205__paper_ii_r4_arxiv_v5/TASK_STATUS.md)
holds the scope, the [log](ops/TASK-20261205__paper_ii_r4_arxiv_v5/TASK_LOG.md),
the [evidence](ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md) and the
[review](ops/TASK-20261205__paper_ii_r4_arxiv_v5/reviews/REVIEW_R4.md).

- **Manuscript:** Section 5 writes out steps that the proofs of Lemma 5.4
  and Theorem 5.1 left implicit, and Remark 5.5 gains an example of a law
  with a positive difference; no statement or label changes
  ([comparison](paper_assets/journal_p2_sidma/MATH_DIFF.md)).
- **Packages:** [`submission/p2_sidma/`](submission/p2_sidma/SUBMIT_HERE.md)
  and [`submission/arxiv_p2_v5/`](submission/arxiv_p2_v5/SUBMIT_HERE.md),
  both from `paper-ii-sidma-r4`. `submission/arxiv_p2_v4/` stays as
  uploaded. Paper I and its packages are unchanged.

## Verification gates and blockers

Done in this task, with evidence in the dossier: each changed sentence
rechecked by hand and by exact computations; an independent agent's review
of the mathematical diff (accepted after three additions); `check.py` with
the new checks; the full test suite; the arXiv PDF compared with the SIDMA
PDF by text and position; merge, tag and a rebuild from a clean clone of
the tag equal to the tracked packages by SHA-256.

The replacement of arXiv:2609.13630 was submitted on 2026-12-05 after the
author's approval. The PDF that arXiv compiled has the text of the package
PDF apart from arXiv's stamp. It is submitted and awaits announcement; it
is not public, and its version number is not yet observed.

The hosted `test` jobs of the pull request had not finished at the merge;
read afterwards, they and the `CI` and `Paper II LaTeX` runs on `7bbb774`,
`c4244bb` and `64d4456` completed with success.

Not verified: the proof of the rate theorem by a human referee. The review
named above was made by an independent agent, not by a human referee.
Commit and push do not imply mathematical acceptance.

## Exactly one next atomic task

Once arXiv announces the replacement of 2609.13630 submitted on
2026-12-05, confirm that it is numbered v5 and that its PDF, ancillary
files and metadata are those of `submission/arxiv_p2_v5/`, and record the
public version in `knowledge/PUBLICATION_HISTORY.md`.
