# Current status

```text
repository=falker47/ringmin
task=TASK-20261215__roadmap_priority_1_journal_review
mode=STRICT
state=READY_FOR_REVIEW
integration=committed on main together with this file
release_tags=paper-ii-sidma-r4, paper-i-jogo-r3
arxiv_public=2607.28654v5 (cs.CG, cross-list math.OC, read on 2026-12-15), 2609.13630v5
journal_submission=Paper I: Journal of Global Optimization, 2026-12-15; Paper II: SIAM Journal on Discrete Mathematics, 2026-12-15 (author's report)
observed_on=2026-12-15
```

## Current task and scope

The section “Priority 1” of
[`research/NEXT_RESEARCH_STEPS.md`](research/NEXT_RESEARCH_STEPS.md) is
rewritten, and nothing else in that file: the section predated both
submissions. The
[dossier](ops/TASK-20261215__roadmap_priority_1_journal_review/TASK_STATUS.md)
holds the scope, the
[log](ops/TASK-20261215__roadmap_priority_1_journal_review/TASK_LOG.md)
and the
[evidence](ops/TASK-20261215__roadmap_priority_1_journal_review/EVIDENCE.md).

Result: the section names the two submissions, points to
[`knowledge/PUBLICATION_HISTORY.md`](knowledge/PUBLICATION_HISTORY.md),
which owns that record, and ranks first what the journals send, by the
author's decision. The scientific questions below it keep their order and
their text. No ledger, manuscript, package, tag or certificate changes.

## Verification gates and blockers

Run in this task, locally: the roadmap outside the section compared with
`27d1223`; the link of the new section resolved to a heading of the
ledger; the full test suite and the smoke run of the verifier
(`--skip-frontier`); the whitespace checks.

Not verified: nothing of arXiv, of the remote tags or of either journal
was read in this task; the header lines above are carried over from
`27d1223` and the two submissions are taken from the ledger, unchecked.
The hosted CI runs of `27d1223` were not read. Commit and push do not
imply mathematical acceptance.

No blocker.

## Exactly one next atomic task

Once either journal sends its first message (an editor's request, a
referee report or a decision), read it with the author and fix the scope
of the answer as one task. Nothing is due before it.
