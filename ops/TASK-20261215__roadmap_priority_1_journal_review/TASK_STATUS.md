# Task Status

```text
task=TASK-20261215__roadmap_priority_1_journal_review
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-15
updated_at=2026-12-15
```

## Objective

Rewrite the section “Priority 1” of
[`research/NEXT_RESEARCH_STEPS.md`](../../research/NEXT_RESEARCH_STEPS.md),
and nothing else in that file, so that it says that both manuscripts are
submitted and which priority comes first while the journals evaluate
them.

## Scientific or engineering question

Editorial only. Which priority does the roadmap rank first after the two
submissions of 2026-12-15? The answer is a decision of the author, taken
in this task among three proposed options. No mathematical claim is made
or changed.

## In scope

- the section “Priority 1” of the roadmap, lines 37 to 56 at `27d1223`;
- `CURRENT_STATUS.md`;
- this dossier.

## Out of scope

- every other section of the roadmap: the order and the text of the
  scientific questions stay as they are;
- [`knowledge/PUBLICATION_HISTORY.md`](../../knowledge/PUBLICATION_HISTORY.md),
  which owns the record of the two submissions: read, not written;
- `PROJECT_KNOWLEDGE.md` and the other ledgers: no stable claim changes;
- every other tracked file, even where it still reads as before the
  submissions;
- the journals' sites: not read.

## Expected delta

One section of `research/NEXT_RESEARCH_STEPS.md` replaced.
`CURRENT_STATUS.md` rewritten for this task. Three new files in this
folder. No other file.

## Protected paths potentially affected

- `research/NEXT_RESEARCH_STEPS.md`: the sole ranked roadmap. The lines
  before and after the section are compared with `27d1223`.
- `knowledge/PUBLICATION_HISTORY.md`: not changed. The new section links
  one of its headings, and the link is resolved against the file.

## Completion gates

- [x] the priority chosen by the author among three proposed
- [x] the section rewritten; the rest of the file identical to `27d1223`
- [x] the section gives only the date and the two journals of the
  submissions and leaves the rest to the ledger; its one link resolves
- [x] no manuscript number of a journal in the new section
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

The section “Priority 1” of the
[roadmap](../../research/NEXT_RESEARCH_STEPS.md) is rewritten with the
priority that the author chose. For Paper II it keeps the ledger's words
“by the author's report”. The review of the diff reworded three sentences
of the text that the author had seen, without changing the priority; the
[log](TASK_LOG.md) lists them, and the final text goes to the author
before the commit.

Not covered: anything from the journals after the submissions; the other
tracked files that still read as before them.

Next atomic task: the one of `CURRENT_STATUS.md`.
