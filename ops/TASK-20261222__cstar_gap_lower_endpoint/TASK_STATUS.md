# Task Status

```text
task=TASK-20261222__cstar_gap_lower_endpoint
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-22
updated_at=2026-12-22
```

## Objective

Enter in the ledger the bound `C_* >= 0.140861865114`, which is on `main`
in `research/cstar_gap_certificate_2026-12/`, as the lower endpoint of
`C_*`, with its class, its dependence and the state of its review; and
bring the note, `CURRENT_STATUS.md` and this dossier in line with it.

## Scientific or engineering question

No new mathematical question. Which class does the bound have in the
ledger, what becomes of the endpoint it replaces, and what does the
record of the review of 2026-12-22 cover and not cover?

The class is the one that the note gives and that the review of
2026-12-22 recommends: proved corollary of Proposition G and of Theorem C
of the note, of the certified checks on `cert/gap_n1600.json` and of the
global-limit theorem, on which it depends. The endpoint
`0.140859570128` stays in the entry as a true bound by a different
method (Theorem 5, second neighbours).

## In scope

- the entry “Second-neighbour and cyclic-word certificates: narrower
  endpoints (December 2026 notes)” of
  [`knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`](../../knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md):
  its first paragraph, its table, “Consequences”, “Not implied” and
  “Review status”;
- [`research/cstar_gap_certificate_2026-12/NOTE.md`](../../research/cstar_gap_certificate_2026-12/NOTE.md):
  the header, one dated paragraph after it, the status phrases of
  Sections 0, 4.3 and 9, the status blocks of Sections 9, 10, 12 and 13,
  and three corrections that the review asked for (Sections 2.1, 4.2
  and 9);
- `CURRENT_STATUS.md`;
- this dossier.

## Out of scope

- the proofs, the numbers and the classifications of the note outside
  the places above;
- every certificate, verifier, generator, control, check, test and log
  of the folder: read and run, not written;
- `research/cstar_structure_2026-12/`: read, not written. Its
  Proposition S and the value `C_1` are not entered in the ledger;
- the two earlier notes of December 2026 and every other entry of the
  ledger;
- manuscripts, submitted packages, tags;
- [`research/NEXT_RESEARCH_STEPS.md`](../../research/NEXT_RESEARCH_STEPS.md):
  read, not written, because no priority changes (see the log);
- `PROJECT_KNOWLEDGE.md`, `README.md` and the other ledgers;
- the review of `RINGMIN_REVIEW_PROTOCOL.md` and its registry;
- tracking the report and the code of the review of 2026-12-22 in this
  repository: the author's decision, not taken here.

## Expected delta

Three tracked files modified: the global ledger, the note and
`CURRENT_STATUS.md`. Three new files in this folder. No other file.

## Protected paths potentially affected

- `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`: the owner of the claim. Only
  the entry named above changes. Its heading and its anchor are kept,
  since other documents link to them or name them.
- `research/cstar_gap_certificate_2026-12/`: the sixteen files besides
  `NOTE.md` must be byte-identical to `55a60a7`, so that the hashes
  listed in Section 11 of the note stay valid. Checked with
  `git status --short` and with the hashes of the files as stored by git.

## Completion gates

- [x] the entry has `0.140861865114` as the lower endpoint of `C_*`,
  with its class and its dependence on the global-limit theorem
- [x] `0.140859570128` stays in the entry as a true bound by a different
  method
- [x] `C_1` and Proposition S are not entered
- [x] the review of 2026-12-22 recorded as it is: what it covered, what
  it did not, the same model as the author, not the protocol review
- [x] no stable claim written in a second ledger; no pointer left with
  the old endpoint as the current one in a ledger or in a status file
- [x] the note: header, status blocks and the three corrections; no
  certificate, verifier, script, test or log touched
- [x] roadmap read; not changed, with the reason recorded
- [x] `CURRENT_STATUS.md` rewritten, with exactly one next atomic task
- [x] the verifier run on `cert/gap_n1600.json` with `python -I -S`:
  pass, with the numbers of the note
- [x] tests of the folder and full test suite, local
- [x] `git status --short` and the complete diff inspected, new files
  read in full, whitespace and link checks passed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None. By the instruction of this task, commit and push to `main` waited
for the author's explicit yes. It was given on 2026-12-22 (last entry of
the [log](TASK_LOG.md)).

## Handoff

The entry of the ledger now owns
`0.140861865114 <= C_* <= 0.140862974434`. The ledger and the note carry
the same record of the review of 2026-12-22. That record is taken from
the report of the review, which was read in this task; the report and
the code of the review are not in the repository, and none of that code
was run here.

Not covered, and left as it is:

- `research/cstar_structure_2026-12/NOTE.md` still says in its header
  that its branch is not on `main`, and names the enclosure with the old
  lower endpoint as the one of the ledger. That was true when it was
  written. A dated status paragraph there is a small task of its own;
- the verifier of the note requires `claim > 0.140859570128` and its
  text calls that number the certified lower endpoint of the ledger. The
  ledger and the note say so; the verifier is not edited;
- a remark of the review is not entered anywhere: the bound also holds
  for `liminf R*(n)/n^2` without the existence of the limit. No tracked
  note states that form, so the ledger does not either;
- the paragraph “Current scientific frontier” of the roadmap still names
  `[C_term+eta_width,U_4]` as the strongest explicit interval, and its
  section “Subsequent asymptotic scientific questions” still asks for a
  tractable primal/dual method. Whether the December notes change that
  question or its rank is the author's decision;
- `README.md` and `PROJECT_KNOWLEDGE.md` do not name the endpoints;
- the report and the code of the review of 2026-12-22 are not tracked;
- a review of the commits after `4e02eb5` under
  `RINGMIN_REVIEW_PROTOCOL.md`.

Next atomic task: the one of `CURRENT_STATUS.md`.
