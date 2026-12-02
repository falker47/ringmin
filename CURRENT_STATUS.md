# Current status

```text
repository=falker47/ringmin
task=TASK-20261201__final_delivery
mode=STRICT
state=READY_FOR_REVIEW
integration=PR #30, PR #32, PR #31 merged into main
release_tags=paper-ii-sidma-r3, paper-i-jogo-r2
arxiv_public=2607.28654v4, 2609.13630v4
observed_on=2026-12-02
```

## Current task and scope

Final delivery of both papers: two journal-ready manuscripts with their
submission packages and two arXiv replacement packages. The
[dossier](ops/TASK-20261201__final_delivery/PLAN.md) holds the plan, the
[log](ops/TASK-20261201__final_delivery/TASK_LOG.md), the
[evidence](ops/TASK-20261201__final_delivery/EVIDENCE.md) of every gate and
the [reports](ops/TASK-20261201__final_delivery/reviews) of the independent
agents.

- **Paper I**, for the Journal of Global Optimization:
  [`paper_assets/journal_p1_jogo/`](paper_assets/journal_p1_jogo/MATH_DIFF.md).
- **Paper II**, for the SIAM Journal on Discrete Mathematics:
  [`paper_assets/journal_p2_sidma/`](paper_assets/journal_p2_sidma/MATH_DIFF.md).
  Its Section 5 is new: an explicit convergence rate for quantile
  templates.
- **Packages and the author's remaining actions:**
  [`submission/`](submission/AUTHOR_ACTIONS_IT.md).

Both paper lines, the public arXiv sources and the research sprint of
November 2026 are merged into the integration branch with merge commits.

## Verification gates and blockers

Done in this task, with evidence in the dossier:

- independent review of the rate theorem: accepted, four required changes
  applied;
- independent review of the seam-onset law: finite certificate for
  `k<=5000` and proof for every `k` accepted; it enters Paper I as a remark,
  not as a theorem;
- from-scratch rechecks of the upper witnesses for `n=3,...,14`, of the
  square-radius brackets, of the two upper bounds of Paper II and of the
  square-radius lower bound;
- every bibliography entry of both manuscripts against its source, and the
  21 references added in this task clause by clause;
- every test suite and verifier on the integrated tree.

Paper II is public as arXiv:2609.13630v4 since the replacement of
2026-12-01, and the PDF that arXiv compiled has the text of the package
PDF; the record is in
[`knowledge/PUBLICATION_HISTORY.md`](knowledge/PUBLICATION_HISTORY.md).

SIAM's policy on artificial intelligence was read on 2026-12-02. The
Acknowledgment of Paper II now closes with the statement it asks for; this
is revision 3 of the Paper II tag, and the public arXiv:2609.13630v4 keeps
the earlier sentence.

Not verified: the proof of the rate theorem by a human referee; the builds
of arXiv for Paper I and of Editorial Manager; the JOGO submission form
behind the login; other builds of the Windows Python alias. Supnick's 1957 paper was not read in full.

No blocker inside the repository. The uploads need the author's accounts.
The statements on the use of AI in both manuscripts are drafts for the
author to approve.

Commit and push do not imply mathematical acceptance. The reviews named
above were made by independent agents, not by a human referee.

## Exactly one next atomic task

After the author has replaced arXiv:2607.28654 with the package in
`submission/arxiv_p1_v5/` and the new version is public, confirm that it is
numbered v5 and that its metadata are those of the package, and record the
public version in `knowledge/PUBLICATION_HISTORY.md`.
