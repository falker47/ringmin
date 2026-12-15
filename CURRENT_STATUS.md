# Current status

```text
repository=falker47/ringmin
task=TASK-20261215__roadmap_two_presubmission_sentences
mode=STRICT
state=READY_FOR_REVIEW
integration=committed on main together with this file
release_tags=paper-ii-sidma-r4, paper-i-jogo-r3
arxiv_public=2607.28654v5 (cs.CG, cross-list math.OC, read on 2026-12-15), 2609.13630v5
journal_submission=Paper I: Journal of Global Optimization, 2026-12-15; Paper II: SIAM Journal on Discrete Mathematics, 2026-12-15 (author's report)
observed_on=2026-12-15
```

## Current task and scope

Two sentences of
[`research/NEXT_RESEARCH_STEPS.md`](research/NEXT_RESEARCH_STEPS.md)
outside its section “Priority 1” predated the two submissions. They are
reworded, and nothing else in that file. The
[dossier](ops/TASK-20261215__roadmap_two_presubmission_sentences/TASK_STATUS.md)
holds the scope, the
[log](ops/TASK-20261215__roadmap_two_presubmission_sentences/TASK_LOG.md)
and the
[evidence](ops/TASK-20261215__roadmap_two_presubmission_sentences/EVIDENCE.md).

Result: the first sentence of “Subsequent asymptotic scientific
questions” no longer waits for a review packet that already exists, and
the last paragraph of “Closed directions to preserve” no longer speaks
of one final paper. Both texts are the author's decision. The scientific
questions keep their order and their mathematical content. No ledger,
manuscript, package, tag or certificate changes.

## Verification gates and blockers

Run in this task, locally: the roadmap compared line by line with
`144bb6e` (four lines differ); the full test suite and the smoke run of
the verifier (`--skip-frontier`); the whitespace checks.

Not verified: nothing of arXiv, of the remote tags or of either journal
was read in this task; the header lines above are carried over from
`144bb6e`. The lines of the roadmap that this task leaves were compared
with `144bb6e`, not with the ledgers. The hosted CI runs of `144bb6e`
were not read. Commit and push do not imply mathematical acceptance.

No blocker.

## Exactly one next atomic task

Once either journal sends its first message (an editor's request, a
referee report or a decision), read it with the author and fix the scope
of the answer as one task. Nothing is due before it.
