# Current status

```text
repository=falker47/ringmin
task=TASK-20261209__paper_i_r3_tag_rebuild
mode=STRICT
state=READY_FOR_REVIEW
integration=committed on main together with this file
release_tags=paper-ii-sidma-r4, paper-i-jogo-r3
arxiv_public=2607.28654v4, 2609.13630v5 (abstract pages read on 2026-12-09 by the revision 3 task)
observed_on=2026-12-09
```

## Current task and scope

The release tag of revision 3 of the Paper I manuscript, and the rebuild of
both Paper I packages from it. The
[dossier](ops/TASK-20261209__paper_i_r3_tag_rebuild/TASK_STATUS.md) holds
the scope, the [log](ops/TASK-20261209__paper_i_r3_tag_rebuild/TASK_LOG.md)
and the [evidence](ops/TASK-20261209__paper_i_r3_tag_rebuild/EVIDENCE.md).

- **Tag:** the annotated tag `paper-i-jogo-r3` is on the remote, on commit
  `55d16bf` of `main`. It was created in this task, on the author's
  instruction, after a build from a clean clone of that commit had matched
  the tracked packages.
- **Rebuild:** [`submission/p1_jogo/`](submission/p1_jogo/SUBMIT_HERE.md)
  and [`submission/arxiv_p1_v5/`](submission/arxiv_p1_v5/SUBMIT_HERE.md)
  built from a clean clone of the tag are byte-identical to the tracked
  ones: ten files, ten equal SHA-256 digests.
- **Texts:** the five texts that asked the author to create the tag now say
  that it exists. No manuscript source, PDF, built package file or digest
  changes.

Revision 3 itself is in its own
[dossier](ops/TASK-20261209__paper_i_jogo_r3/TASK_STATUS.md).

## Verification gates and blockers

Done in this task, with evidence in the dossier: the tag and its commit
read back from the remote; the build of the Paper I packages from a clone
of the tag; the ten digests against `submission/SHA256SUMS` at the tag;
`sha256sum -c` over its 23 lines; `tests/test_journal_p1_jogo.py` at the
tag.

Not verified: a build on another machine or TeX distribution; arXiv's and
Editorial Manager's own compilation; the hosted CI runs of `55d16bf`, which
were not read; Appendix D by a human referee; the PDF, ancillary files and
metadata of arXiv:2609.13630v5 against `submission/arxiv_p2_v5/`. The full
test suite and the verifiers of Section 10 were last run by the revision 3
task, not at the tag. Commit and push do not imply mathematical acceptance.

No blocker.

## Exactly one next atomic task

Once the author has submitted the arXiv replacement of 2607.28654 (v5) from
`submission/arxiv_p1_v5/`, compare the PDF that arXiv compiles and the
metadata of the submission with the package.
