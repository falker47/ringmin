# Evidence

## Environment

```text
repository_head=190436f (worktree on research/cstar-bracket-2026-12; equal to refs/heads/main of the remote, read at 11:37)
working_tree=clean at startup
platform=Windows 11 (x86_64), Git Bash
python=3.14.3, pytest 9.0.2
dependency_source=the environment installed on this machine; nothing installed in this task
task_mode=STRICT
```

## Claim ledger

This task proves nothing. The first five rows are the classes that the
ledger entry records; their evidence is in the notes.

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| Lemma 4, Theorem 5, Lemma 6 (December 18 note); Theorem U, Lemma W, Theorem Q (later note) | exact theorems, author-internal | written proofs in the notes | adversarial review of 2026-12-20, by the author's report | no review under `RINGMIN_REVIEW_PROTOCOL.md`; not read again in this task beyond what the summary needs |
| Inequality (D) for three stored pairs; premise (C) for six stored placements | computer-certified finite results | the three verifiers, run again here on the nine certificates | the verifiers share no code with the generators; (D) and (C) re-proved with independent code in that review, by the author's report | `--all-pairs` not run for `204800` labels; `--paranoid` not run here |
| `0.140859570128 <= C_* <= 0.140862974434` | proved corollary; depends on the global-limit theorem | later note, Corollary L and Section 2.3 | as the two rows above | the global-limit theorem is outside the review of 2026-12-20; its own entry records “external acceptance pending” |
| `0.088410198598 <= C_2 <= 0.088425558243` | conditional claim | later note, Section 5 | as the first two rows | conditional on the radius-profile limit of Paper II, under review at a journal and outside the review of 2026-12-20 |
| Finite-size law, point estimates, float tables, search scores | numerical observations | the notes | no | no certified statement uses them |
| `main` reached `190436f` on 2026-12-20 by a fast-forward push from `4e02eb5`, with 61 added files and no modified file | engineering fact | `git reflog` of `origin/main`; `git ls-remote`; `git diff --name-status 4e02eb5 190436f` | yes (git) | the reflog is local to this worktree's repository |
| The review of 2026-12-20: six statements, no gap, no counterexample, (D) and (C) re-proved with independent code, four things not covered, not the protocol review | the author's report | the task; the author's record of that session | no | its report and code are not in the repository; nothing of it was run again |
| Outside the two notes, the ledger and `CURRENT_STATUS.md` no tracked file changes; certificates and verifiers are those of `190436f` | engineering fact | `git status --short`, `git diff --stat`, hashes of the stored files | yes (git) | |

## Commands and checks

Run in this task, locally, from `research/cstar_bracket_2026-12/`. `V18`
stands for `../fable_cstar_2026-12`. The verifier runs were made at
`190436f` with a clean tree, before any edit.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `python -I -S -B V18/cert/verify_m2_certificate.py V18/cert/m2_s0_2over5_k128_d3.json` | exit 0; `PASS`; `cells 2097152 = fast-P0 2073408 + P0 0 + P1 22306 + subdivided 1438; boxes 64576, deepest level 3`; `J / pi_upper >= 0.140839831359137`; `claim (lower bound on C_*) = 0.140839831359000`; 2 s | (D) on all `128^3` cells in exact integers, and the claim against the exact integral | Theorem 5, the limit theorem |
| the same verifier on `lower/m2_s0_19over50_k192_d6.json` | exit 0; `PASS`; `cells 7077888 = fast-P0 6954440 + P0 0 + P1 117834 + subdivided 5614; boxes 1964016, deepest level 6`; `J / pi_upper >= 0.140859570128514`; `claim (lower bound on C_*) = 0.140859570128000`; 26 s | (D) on all `192^3` cells; the lower endpoint of `C_*` | the same |
| `python -I -S -B lower/verify_quadratic_claim.py lower/c2_m2_s0_71over200_k192_d6.json` | exit 0; `PASS`; `cells 7077888 = fast-P0 6885504 + P0 0 + P1 179416 + subdivided 12968; boxes 6893536, deepest level 6`; `J2 / pi_upper >= 0.088410198598143`; `claim (lower bound on C_2) = 0.088410198598000`; 89 s | (D) on all `192^3` cells; the lower endpoint for the quadratic profile | Theorem Q, the radius-profile limit; the output names `C_2` without the condition |
| `python -I -S -B upper/verify_cyclic_certificate.py upper/cert/cyclic_n03200_seam_repair.json` | exit 0; `PASS`; `n = 3200, power = 1`, arcs examined 5809; `claim (upper bound on C_*) = 0.140944565714000` | (C) on the arcs shorter than 1, in exact integers | all pairs; Theorem U; the limit theorem |
| the same on `upper/cert/cyclic_n01600.json` | exit 0; `PASS`; `n = 1600, power = 1`, arcs examined 2825; claim `0.140950405479000` | the same | the same |
| the same on `upper/cert/cyclic_n12800.json` | exit 0; `PASS`; `n = 12800, power = 1`, arcs examined 22521; claim `0.140873326047000` | the same | the same |
| the same on `upper/cert/cyclic_n204800.json` | exit 0; `PASS`; `n = 204800, power = 1`, arcs examined 361128; `L / (pi_lower n D) <= 0.140862974432827`; `claim (upper bound on C_*) = 0.140862974434000`; 3 s | the same; the upper endpoint of `C_*` | the same |
| the same on `upper/cert/c2_cyclic_n12800.json` | exit 0; `PASS`; `n = 12800, power = 2`, arcs examined 43174; `claim (upper bound on C_2) = 0.088435457442000` | the same, for the marks `(i/n)^2` | all pairs; the radius-profile limit; the output names `C_2` without the condition |
| the same on `upper/cert/c2_cyclic_n204800.json` | exit 0; `PASS`; `n = 204800, power = 2`, arcs examined 692844; `L / (pi_lower n D) <= 0.088425558241381`; `claim (upper bound on C_2) = 0.088425558243000`; 4 s | the same; the upper endpoint for the quadratic profile | the same |
| the lines `PASS`, `cells`, `J`, `J / pi_upper` and `claim` of the first three runs against `V18/logs/verify_k128_d3.log`, `logs/verify_lower.log` and `logs/verify_c2_lower.log` as stored by git | equal, the path after `PASS` aside for the first | the runs reproduce the recorded logs | the six cyclic runs have no recorded log of a plain run; their claims are those of the table of Section 2.3 of the later note |
| `git show HEAD:<path> \| sha256sum` on the nine certificates and on `upper/verify_cyclic_certificate.py` and `lower/verify_quadratic_claim.py` | eleven hashes, each equal to the one in the note that lists it | the stored files are the ones the notes describe | the December 18 verifier has no hash in a note (computed here: `b6cb426d…51d41c`) |
| `python -B -m pytest -p no:cacheprovider -o addopts=""`, full suite, at `190436f` before any edit, started at 11:43:10 | exit 0; `149 passed, 6 skipped in 147.18s` | the code and the artifacts of the tree | nothing about the two notes: a search in `tests/`, `independent_check/`, `scripts/` and `.github/` finds no file that names the two folders, the global ledger, the roadmap or `CURRENT_STATUS.md` |
| the same, with `-rs`, on the edited tree, started at 11:49:46 | exit 0; `149 passed, 6 skipped in 99.95s`. Skipped: five tests that need `pdflatex`, one whose external inputs are not on this machine | the same, after the edits | the same; not a hosted run |
| a script that resolves every relative link and in-file anchor of the four edited files and of the three files of this folder (GitHub heading slugs) | 21 links and anchors, none broken, at 12:01 on the final text | the pointers of the ledger, of `CURRENT_STATUS.md` and of this dossier resolve | the rendering on GitHub was not opened |
| `git ls-remote --heads origin` and `git fetch origin main` | `refs/heads/main` and `refs/heads/research/cstar-bracket-2026-12` at `190436f`; `refs/heads/fable/cstar-2026-12` at `7803f90` | the task starts from the commit of the remote | |
| `--paranoid`, `--all-pairs`, the negative controls, the generators, the word search, `verify.py`, the hosted CI runs of `190436f` | not run, not read | | |

The script of the link check and of the whitespace check below was
written for this task and is not kept in the repository.

## Artifact and provenance checks

No artifact is written. Read only:

- artifact paths: the nine certificates listed above
- generating source/command: as recorded in Section 9 of the December 18
  note and Section 7 of the later note; not run again
- generation commit: `7803f90` for the first certificate, `190436f` for
  the other eight
- schema/hash: sha256 of the stored files equal to the notes (table above)
- independent verifier: the three standard-library verifiers, run here
- reproducibility limitation: the runs read the working copies. Eight
  of them are byte-identical to the stored files. The first certificate
  carries the carriage return that a checkout with `core.autocrlf=true`
  adds (sha256 `9e0a2ba4…`, as Section 1 of the later note records); its
  verifier accepts it

## Failed checks and negative evidence

- no check failed: nine `PASS`, two full runs of the test suite with exit
  0, no whitespace finding, no broken link
- the independent read of the diff (entry of 12:00 of the
  [log](TASK_LOG.md)) found one sentence of the ledger that the first
  draft left false, “The strongest current lower endpoint is supplied by
  the four-level common-chain entry”, and two places where the record of
  the review of 2026-12-20 said more than its source. The log lists the
  corrections. It also found one imprecise quantity, `liminf b_n^(2)/n`
  for `(1/pi) liminf b_n^(2)/n`, a word that reads as a class
  (“numerical”), two missing section numbers and an incomplete sentence
  on which endpoints of the first note are superseded: all corrected
- the first wording of the four pointers, “computer-certified and of a
  different class”, was replaced before that read, for the reason in the
  entry of 11:46 of the log
- left as found, outside what this task edits: the row of `C_2` in the
  table of Section 0 of the later note names `liminf b_n^(2)/n` without
  the factor `1/pi`

## Final diff inspection

Made at 12:01, after the last edit of the four tracked files; this file
and the log were completed after it and checked again for whitespace.

- `git status --short`: `CURRENT_STATUS.md`,
  `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`,
  `research/cstar_bracket_2026-12/NOTE.md` and
  `research/fable_cstar_2026-12/NOTE.md` modified; this folder untracked;
  nothing else
- `git diff --numstat`: `37 25 CURRENT_STATUS.md`,
  `85 2 knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`,
  `45 2 research/cstar_bracket_2026-12/NOTE.md`,
  `45 1 research/fable_cstar_2026-12/NOTE.md`
- complete `git diff` inspected: yes, the four tracked files. In the
  ledger the two removed lines are the last line of a paragraph of the
  Paper II entry and one of “Asymptotics”, each put back with a sentence
  appended; in the notes the removed lines are the two `state=` lines
  and the table cell of Section 0 of the later note
- untracked additions inspected directly: yes, the three files of this
  folder, read in full
- direct whitespace check for untracked additions: a script (trailing
  whitespace, space before tab, blank line at the end, final newline) on
  each of the three files, no finding; the same on the four tracked
  files, no finding
- `git diff --check`: no output, exit 0
- protected paths unexpectedly changed: none. In the two folders of the
  notes only the two `NOTE.md` are modified; no manuscript, package,
  certificate, verifier, test or roadmap file is
- generated files unexpectedly changed: none; the runs used `python -B`
  and left no file behind

## Residual uncertainty

The two enclosures are as strong as their premises. For `C_*` these are
six author-internal statements, two exact finite checks and the
global-limit theorem; for `C_2`, in addition, the radius-profile limit of
a manuscript under review. The review of 2026-12-20 is recorded on the
author's report and is not the protocol review. No all-pairs run exists
for the two certificates with `204800` labels. The tests and the
verifier runs are local; the hosted CI runs of `190436f` were not read.
The header lines of `CURRENT_STATUS.md` on tags, arXiv and journals are
carried over from `4e02eb5`.
