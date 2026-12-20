# Current status

```text
repository=falker47/ringmin
task=TASK-20261220__cstar_bracket_integration
mode=STRICT
state=READY_FOR_REVIEW
integration=committed on main together with this file
release_tags=paper-ii-sidma-r4, paper-i-jogo-r3
arxiv_public=2607.28654v5 (cs.CG, cross-list math.OC, read on 2026-12-15), 2609.13630v5
journal_submission=Paper I: Journal of Global Optimization, 2026-12-15; Paper II: SIAM Journal on Discrete Mathematics, 2026-12-15 (author's report)
observed_on=2026-12-20
```

## Current task and scope

Two research commits reached `main` on 2026-12-20, `7803f90` and
`190436f`, with new files only under `research/fable_cstar_2026-12/` and
`research/cstar_bracket_2026-12/`. This task writes their result into the
status documents. It adds no mathematics and changes no certificate,
verifier, generator, control or log. The
[dossier](ops/TASK-20261220__cstar_bracket_integration/TASK_STATUS.md)
holds the scope, the
[log](ops/TASK-20261220__cstar_bracket_integration/TASK_LOG.md) and the
[evidence](ops/TASK-20261220__cstar_bracket_integration/EVIDENCE.md).

Result:

- the [global ledger](knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md#second-neighbour-and-cyclic-word-certificates-narrower-endpoints-december-2026-notes)
  has one new entry, which owns the new endpoints of `C_*` and of `C_2`
  with their classes; four existing passages of that ledger point to it
  and are otherwise unchanged;
- the two notes say that they are merged into `main` at `190436f` and
  record, in their Section 8, the adversarial review of 2026-12-20 and
  what it does not cover;
- the [roadmap](research/NEXT_RESEARCH_STEPS.md) is not changed: its
  first priority and the order of its questions stay as they are.

## Verification gates and blockers

Run in this task, locally: the three verifiers on the nine certificates
(all pass, with the numbers of the notes); the hashes of the certificates
as stored by git against the notes; the full test suite; the whitespace
checks.

Not verified: the adversarial review of 2026-12-20 is recorded by the
author's report; its report and its code are not in the repository and
nothing of it was run again here. The `--paranoid` and `--all-pairs`
modes, the negative controls and the generators were not run. The
global-limit theorem and the radius-profile limit of Paper II were not
re-examined. No review under `RINGMIN_REVIEW_PROTOCOL.md` of the commits
after `4e02eb5` is recorded in the repository; its registry was not
read. The hosted CI runs of `190436f` were not read.
The header lines on tags, arXiv and journals are carried over from
`4e02eb5`. Commit and push do not imply mathematical acceptance.

No blocker.

## Exactly one next atomic task

Once either journal sends its first message (an editor's request, a
referee report or a decision), read it with the author and fix the scope
of the answer as one task. Nothing is due before it; a research task on
`C_*` or `C_2` starts only when the author opens one.
