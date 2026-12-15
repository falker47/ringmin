# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1), from the clock of this machine.

## 2026-12-15 17:20 — Startup

- the time is approximate: the first command of the task was not timed
- repository HEAD: `144bb6e` on `main`, equal to `refs/heads/main` of the
  remote
- working-tree state: clean
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`,
  `research/NEXT_RESEARCH_STEPS.md` in full, the three templates and, as
  a model, the dossier of
  `TASK-20261215__roadmap_priority_1_journal_review`
- task mode: STRICT, since the roadmap is the sole ranked source of
  priorities and both sentences stand in its scientific sections
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risks: a change of the order or of the mathematical content of
  the questions; a statement about the submitted manuscripts that no
  source supports; a text set without the author

## 2026-12-15 17:24 — What the two sentences referred to

- both sentences entered the roadmap with commit `13ddb41` of 2026-09-11
  (`git log -S` on each). At that commit the section “Priority 1” was
  “Complete the authorized research-completion goal” and asked for “a
  versioned v2/journal candidate” and “one independent external review
  packet”
- “the goal's final review packet” is
  `ops/GOAL-20260911__conclude_study/FINAL_REVIEW_PACKET.md`, first
  committed with `3beb8d7` on 2026-09-11. The section “Superseded
  replacement strategy, 2026-09-11” of
  `knowledge/PUBLICATION_HISTORY.md` links it as “historical”. Read as
  “once the packet exists”, the condition “After the goal's final review
  packet” has held since that day. The packet records its own external
  acceptance as pending
- “the final paper” is the single replacement candidate of that goal,
  `paper_assets/v2/`, which the same section marks
  `EDITORIALLY_SUPERSEDED`. The section “Current two-manuscript
  architecture, 2026-09-16” of the ledger replaced it with two
  manuscripts, and the section “Journal manuscripts and replacement
  packages, 2026-12-01” records both as submitted on 2026-12-15
- `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`: neither phrase occurs. Its
  section “Primary open problems” lists the open questions and leaves
  their ranking to the roadmap

## 2026-12-15 18:28 — The author's choice

- shown to the author at 17:26, for each sentence: two new texts and the
  option to leave it as it is, each with the lines as they would stand
  in the file
- first sentence: drop the condition, or replace it with “Once the
  author opens a research task,”. The author chose to drop it, so that
  only “Priority 1” says when a question starts
- second sentence: a rule for each manuscript, or the same sentence with
  “Each submitted manuscript” as its subject, which states a fact about
  both submitted manuscripts that this task does not verify. The author
  chose the rule
- the answer had come by 18:28; no file was written before it

## 2026-12-15 18:29 — The two sentences

- lines 61 and 62 and lines 85 and 86 of
  `research/NEXT_RESEARCH_STEPS.md` replaced by the chosen texts; the
  CRLF line endings of the working copy kept
- lines 63 to 66 are not rewrapped, so the new line 62 is short
- compared with `144bb6e` line by line: 93 lines before and after, and
  only those four differ
- `CURRENT_STATUS.md` rewritten; this dossier written

## 2026-12-15 18:36 — Review of the diff before the commit

- four read-only reviews of what this task wrote (single ownership of
  each claim, shorter wording, references that resolve, depth of the
  claims)
- the four lines of the roadmap: no finding. Read in the full file they
  change no claim, ranking or rule, and the new sentence on dependencies
  reads as a rule
- links, commits, line numbers, quoted headings and the header of
  `CURRENT_STATUS.md`: one failure, in this log. The entry of 18:29 said
  “94 lines before and after”. The roadmap has 93: the script counted
  the empty string after the last newline. Corrected here and in the
  script
- `CURRENT_STATUS.md`: “delivered on 2026-09-11” said more than was
  read, since only the first commit of the packet was checked: now “a
  review packet that already exists”. The chronology of the choice is
  left to this log. “Not verified” now says that the other lines of the
  roadmap were not compared with the ledgers
- [`TASK_STATUS.md`](TASK_STATUS.md): the question no longer restates the
  packet and the submissions. The first two items not covered name
  their places, and the first no longer sets the roadmap against the
  global ledger, which names `U_4` in two places of its own
- this log: in the entry of 17:24 the condition is given the reading
  under which it holds; the entries of 17:20, 18:28 and 18:29 shortened
- the texts of the two sentences are as the author chose them

## 2026-12-15 18:40 — Final checks

- the comparison of the roadmap with `144bb6e`, run again at 18:37: only
  lines 61, 62, 85 and 86 differ
- full test suite, started at 18:37:54 on the final text of the two
  tracked files: `149 passed, 6 skipped, 4 subtests passed in 62.72s`,
  exit 0; `verify.py --start 3 --stop 8 --skip-frontier`: exit 0, `n=03`
  to `n=08` pass
- [`EVIDENCE.md`](EVIDENCE.md) written, with the checks behind the gates
- `git status --short`, the complete diff, the three untracked files read
  in full and the whitespace checks: as in the last sections of the
  evidence
- state `READY_FOR_REVIEW`; commit and push wait for the author's word

## 2026-12-15 19:10 — The author's word

- the diff of the roadmap and the results of the checks shown to the
  author after the final checks
- the author asked for the commit
- this entry added after the final checks; the whitespace check of this
  file run again, no output
