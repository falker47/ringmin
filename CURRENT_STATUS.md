# Current status

```text
repository=falker47/ringmin
task=TASK-20261222__cstar_gap_lower_endpoint
mode=STRICT
state=READY_FOR_REVIEW
integration=committed on main together with this file
release_tags=paper-ii-sidma-r4, paper-i-jogo-r3
arxiv_public=2607.28654v5 (cs.CG, cross-list math.OC, read on 2026-12-15), 2609.13630v5
journal_submission=Paper I: Journal of Global Optimization, 2026-12-15; Paper II: SIAM Journal on Discrete Mathematics, 2026-12-15 (author's report)
observed_on=2026-12-22
```

## Current task and scope

Two research commits reached `main` on 2026-12-22, `8054de5` and
`55a60a7`, with new files only under `research/cstar_structure_2026-12/`
and `research/cstar_gap_certificate_2026-12/`. This task enters the lower
bound of the second folder in the ledger, as the lower endpoint of `C_*`.
It adds no mathematics and changes no certificate, verifier, generator,
control, check, test or log. The
[dossier](ops/TASK-20261222__cstar_gap_lower_endpoint/TASK_STATUS.md)
holds the scope, the
[log](ops/TASK-20261222__cstar_gap_lower_endpoint/TASK_LOG.md) and the
[evidence](ops/TASK-20261222__cstar_gap_lower_endpoint/EVIDENCE.md).

Result:

- the [entry of the global ledger](knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md#second-neighbour-and-cyclic-word-certificates-narrower-endpoints-december-2026-notes)
  that owns the endpoints of `C_*` has a larger lower endpoint, from the
  gap-duality certificate, with its class and its dependence on the
  global-limit theorem. The previous lower endpoint stays in the entry as
  a true bound by a different method. The entry records the independent
  review of 2026-12-22 and what it does not cover. No other entry and no
  other ledger changes;
- the [note](research/cstar_gap_certificate_2026-12/NOTE.md) says that it
  is on `main` at `55a60a7`, carries the same record of the review in
  its Section 9, and has three small corrections that the review asked
  for;
- the [roadmap](research/NEXT_RESEARCH_STEPS.md) is not changed: its
  first priority and the order of its questions stay as they are.

## Verification gates and blockers

Run in this task, locally: the exact verifier on the certificate of the
new endpoint, with `python -I -S` (pass, with the numbers of the note);
the hashes of the sixteen files of the folder as stored by git against
the note; the tests of the folder; the full test suite; the whitespace
and link checks. Read: the hosted CI run of `55a60a7` on `main`, which
succeeded and does not run the tests or the verifier of that folder.

Not verified: the review of 2026-12-22 is recorded from its report; the
report and the code of the review are not in the repository and none of
that code was run here. The reviewing session and the authoring session
are sessions of the same AI model. The negative controls, the seeded
checks and the generator were not run outside the tests of the folder.
The global-limit theorem, on which both endpoints depend, was not
re-examined. `research/cstar_structure_2026-12/NOTE.md` was not edited:
its header still describes its branch. No review under
`RINGMIN_REVIEW_PROTOCOL.md` of the commits after `4e02eb5` is recorded
in the repository; its registry was not read.
The header lines on tags, arXiv and journals are carried over from
`4e02eb5`. Commit and push do not imply mathematical acceptance.

No blocker.

## Exactly one next atomic task

Once either journal sends its first message (an editor's request, a
referee report or a decision), read it with the author and fix the scope
of the answer as one task. Nothing is due before it; a research task on
`C_*` or `C_2` starts only when the author opens one.
