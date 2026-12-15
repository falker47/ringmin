# Task Status

```text
task=TASK-20261215__roadmap_two_presubmission_sentences
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-15
updated_at=2026-12-15
```

## Objective

Reword two sentences of
[`research/NEXT_RESEARCH_STEPS.md`](../../research/NEXT_RESEARCH_STEPS.md)
that still read as before the two submissions of 2026-12-15, and nothing
else in that file.

## Scientific or engineering question

Editorial only. What should each of the two sentences say now? The
answer is a decision of the author, taken in this task among three
options for each sentence. No mathematical claim is made or changed.

## In scope

- the first sentence of the section “Subsequent asymptotic scientific
  questions”, lines 61 and 62 at `144bb6e`;
- the second sentence of the last paragraph of the section “Closed
  directions to preserve”, lines 85 and 86 at `144bb6e`;
- `CURRENT_STATUS.md`;
- this dossier.

## Out of scope

- every other line of the roadmap: the order of the scientific questions
  and their mathematical content stay as they are;
- [`knowledge/PUBLICATION_HISTORY.md`](../../knowledge/PUBLICATION_HISTORY.md)
  and
  [`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`](../../knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md):
  read, not written;
- `PROJECT_KNOWLEDGE.md` and the other ledgers: no stable claim changes;
- every other tracked file, even where it still reads as before the
  submissions;
- the journals' sites: not read.

## Expected delta

Four lines of `research/NEXT_RESEARCH_STEPS.md` replaced by four.
`CURRENT_STATUS.md` rewritten for this task. Three new files in this
folder. No other file.

## Protected paths potentially affected

- `research/NEXT_RESEARCH_STEPS.md`: the sole ranked roadmap. Every line
  is compared with `144bb6e`.

## Completion gates

- [x] what each sentence referred to, read in the two ledgers and in the
  history of the roadmap
- [x] the text of each sentence chosen by the author among three options
- [x] the two sentences reworded; every other line of the file identical
  to `144bb6e`
- [x] no decision of a journal and no manuscript number in the files of
  this task
- [x] claims classified (engineering facts)
- [x] durable memory updated (`CURRENT_STATUS.md`; no ledger, since no
  stable claim changes)
- [x] full test suite and smoke run of the verifier, local
- [x] `git status --short` and the complete diff inspected, new files read
  in full, whitespace checks passed
- [x] no built or generated file changed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None.

## Handoff

The two sentences of the
[roadmap](../../research/NEXT_RESEARCH_STEPS.md) carry the texts that the
author chose; the [log](TASK_LOG.md) records what each referred to and
the options shown.

Not covered, and left as it is:

- `U_4` as the upper end of the strongest explicit interval, in the
  paragraph of “Current scientific frontier” of the roadmap and in two
  places of the
  [global ledger](../../knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md): the entry
  “General reflected-block transfer and the fourth-block global upper
  bound” and item 3 of “Primary open problems”. The “Consequences” of
  that ledger's entry “Radius-profile limit, certified endpoints and
  explicit rate (Paper II journal draft)” say that a later upper endpoint
  supersedes `U_4`. The ledger owns the claim; none of it was examined
  here;
- the sentence “External acceptance of that final review packet remains
  pending.” in the entry “Complete exact Supnick fixed-order feasibility
  classification” of `knowledge/FIXED_ORDER_THEORY.md`;
- anything from the journals after the submissions.

Next atomic task: the one of `CURRENT_STATUS.md`.
