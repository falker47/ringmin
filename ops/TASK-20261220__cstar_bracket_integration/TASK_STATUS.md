# Task Status

```text
task=TASK-20261220__cstar_bracket_integration
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-20
updated_at=2026-12-20
```

## Objective

Write into the status documents the result that is already on `main` in
`research/fable_cstar_2026-12/` and `research/cstar_bracket_2026-12/`:
the state of the two notes, one ledger entry with the new endpoints and
their classes, `CURRENT_STATUS.md` and this dossier.

## Scientific or engineering question

No mathematical question. Which class does each new endpoint have in the
ledger, and what does the record of the adversarial review of 2026-12-20
cover and not cover? The classes are those that the notes give and that
the author set in the task: the enclosure of `C_*` is a proved
corollary that depends on the global-limit theorem; the enclosure of
`C_2` is a conditional claim on the radius-profile limit of Paper II.

## In scope

- the header, one dated paragraph and Section 8 of
  [`research/fable_cstar_2026-12/NOTE.md`](../../research/fable_cstar_2026-12/NOTE.md);
- the same of
  [`research/cstar_bracket_2026-12/NOTE.md`](../../research/cstar_bracket_2026-12/NOTE.md),
  and one status phrase in the table of its Section 0;
- one new entry of
  [`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`](../../knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md)
  and one pointer to it in each of four existing passages;
- `CURRENT_STATUS.md`;
- this dossier.

## Out of scope

- the proofs, the numbers and the classifications of the two notes
  outside the places above;
- every certificate, verifier, generator, control and log of the two
  folders: read and run, not written;
- manuscripts, submitted packages, tags;
- [`research/NEXT_RESEARCH_STEPS.md`](../../research/NEXT_RESEARCH_STEPS.md):
  read, not written, because no priority changes (see the log);
- `PROJECT_KNOWLEDGE.md`, `README.md` and the other ledgers;
- the review of `RINGMIN_REVIEW_PROTOCOL.md` and its registry.

## Expected delta

Four tracked files modified: the two notes, the global ledger and
`CURRENT_STATUS.md`. Three new files in this folder. No other file.

## Protected paths potentially affected

- `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`: the owner of the claims. The
  existing entries keep every statement; only pointers are added.
- the two folders of the notes: certificates and verifiers must be
  byte-identical to `190436f`. Checked with `git diff --stat` and with
  the hashes of the files as stored by git.

## Completion gates

- [x] header and Section 8 of both notes: merged into `main` at
  `190436f`; the adversarial review of 2026-12-20, what it found, what it
  does not cover, and that it is not the protocol review
- [x] one ledger entry with both enclosures and their classes; the
  existing entries point to it and keep their statements
- [x] no stable claim written in a second ledger
- [x] roadmap read; not changed, with the reason recorded
- [x] `CURRENT_STATUS.md` rewritten, with exactly one next atomic task
- [x] the three verifiers run on the nine certificates: all pass, with
  the numbers of the notes
- [x] full test suite, local
- [x] `git status --short` and the complete diff inspected, new files
  read in full, whitespace checks passed
- [x] no certificate, verifier, manuscript, package or generated file
  changed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None.

## Handoff

The ledger entry “Second-neighbour and cyclic-word certificates: narrower
endpoints (December 2026 notes)” owns the two enclosures. The notes and
the entry carry the same record of the review of 2026-12-20; that record
rests on the author's report, since the report and the code of the review
are not in the repository.

Not covered, and left as it is:

- the paragraph “Current scientific frontier” of the roadmap still names
  `[C_term+eta_width,U_4]` as the strongest explicit interval, and its
  section “Subsequent asymptotic scientific questions” still asks for a
  tractable primal/dual method. Whether the two notes change that
  question or its rank is the author's decision;
- `README.md` and `PROJECT_KNOWLEDGE.md` do not name the new endpoints;
- the output lines of the cyclic and of the quadratic verifier name `C_2`
  without the condition on Paper II; the verifiers are not edited here;
- `--all-pairs` on the two certificates with `204800` labels;
- a review of the commits after `4e02eb5` under
  `RINGMIN_REVIEW_PROTOCOL.md`.

Next atomic task: the one of `CURRENT_STATUS.md`.
