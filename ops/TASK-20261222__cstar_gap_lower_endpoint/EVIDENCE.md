# Evidence

## Environment

```text
repository_head=55a60a7 (worktree on a branch of its own; equal to refs/heads/main of the remote, read at startup)
working_tree=clean at startup
platform=Windows 11 (x86_64), Git Bash
python=3.14.3, pytest 9.0.2
dependency_source=the environment installed on this machine; nothing installed in this task
task_mode=STRICT
```

## Claim ledger

This task proves nothing. The first four rows are the classes that the
ledger entry records; their evidence is in the note.

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| Lemma S, its corollary, the gap spans, Proposition G; Lemmas D, M, V, K and Theorem C | exact theorems, author-internal | written proofs in the note, Sections 2 and 3 | proofs written again in the review of 2026-12-22, by its report | no review under `RINGMIN_REVIEW_PROTOCOL.md`; reviewer and author are sessions of the same model; not read again in this task beyond what the summary needs |
| The hypotheses of Theorem C for the stored `(a, R)` (checks V2 to V5) and `D(a, R)/pi_upper >= 0.140861865114` (check V6) | computer-certified finite results | the verifier, run again here on `cert/gap_n1600.json` | the verifier shares no code with the generator; reproduced with independent code in that review, by its report | the code of the review was not run here |
| `0.140861865114 <= C_* <= 0.140862974434` | proved corollary; depends on the global-limit theorem | the note, Corollary C; the bracket note, Section 2.3 | as the two rows above for the lower endpoint; the review of 2026-12-20, by the author's report, for the upper one | the global-limit theorem is outside both reviews; its own entry records “external acceptance pending” |
| `C_* >= 0.140859570128` | proved corollary; depends on the same theorem; still true, different method | the bracket note, Corollary L | as recorded on 2026-12-20 | superseded as the lower endpoint; not run again here |
| `pi_upper - pi = 2.2550e-45`, `pi_upper > pi` | engineering fact (exact rationals) | code of this task: the two partial sums of the note against an enclosure of `pi` by another formula | yes; it does not import the verifier | checks the corrected sentence of Section 4.2 only |
| `main` reached `55a60a7` on 2026-12-22 by a fast-forward push from `277de06`, with 33 added files and no modified file | engineering fact | `git reflog` of `origin/main`; `git ls-remote`; `git diff --name-status 277de06 55a60a7` | yes (git) | the reflog is local to this repository |
| The review of 2026-12-22: what it did, reproduced and did not cover; same model as the author; not the protocol review | the report of the review | the report, read in this task | no | the report and its code are not in the repository; none of that code was run |
| Outside the ledger, the note and `CURRENT_STATUS.md` no tracked file changes; certificates, verifier, scripts, tests and logs are those of `55a60a7` | engineering fact | `git status --short`, hashes of the stored files | yes (git) | |

## Commands and checks

Run in this task, locally. `F` stands for
`research/cstar_gap_certificate_2026-12`; `python` is `py -3.14`.

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `git ls-remote origin refs/heads/main` | `55a60a7a351385227c90b11e252678d04502c067` | the task starts from the commit of the remote | |
| from `F`: `python -I -S cert/verify_gap_certificate.py --quiet cert/gap_n1600.json`, clean tree, before any edit | exit 0; `PASS`; 14 s; the lines below | checks V1 to V7 on the stored potentials, in exact integers and rationals | the lemmas of the note; the limit theorem |
| the same, on the edited tree, 01:33:28 to 01:33:47 | exit 0; `PASS cert/gap_n1600.json`; `V3  K >= 0: cell pairs 1280800, of which subdivided 7; boxes 1280840, deepest level 2`; `V4  one hosted sign above the capacity: 3354059673 node triples`; `V5  two or more hosted signs: D_end = 0.063455937, S_int = 0.132068487 (rounded down), S_int >= max(0, 2 D_end)`; `D(a, R) >= 0.442530600614813`; `D(a, R) / pi_upper >= 0.140861865114545`; `claim (lower bound on C_*) = 0.140861865114000`; `claim - 0.140859570128 = 0.000002294986000` | the same | the same |
| the nine lines from `PASS` of that run against `logs/verify_n1600.log` as stored by git | identical | the run reproduces the recorded log | |
| the same verifier on the certificate exactly as stored by git (`git show HEAD:F/cert/gap_n1600.json`, sha256 `1591348a…1fe128`) | exit 0; `PASS`; the same lines of numbers | that the stored bytes, not only the working copy, are accepted | |
| `git show HEAD:<path> \| sha256sum` on the sixteen files listed in Section 11 of the note | sixteen hashes, each equal to the note | the stored files are the ones the note describes | |
| `python -B -m pytest -p no:cacheprovider -o addopts="" -q F/tests`, edited tree | exit 0; `9 passed in 39.49s` | the tests of the folder: both certificates, the controls, raised nodes, exact gaps on the reduced file | the controls on the full certificate and the seeded checks as separate runs |
| `python -B -m pytest -p no:cacheprovider -o addopts="" -q`, full suite, at `55a60a7` before any edit, 01:27:00 to 01:28:55 | exit 0; `149 passed, 6 skipped, 4 subtests passed in 108.22s` | the code and the artifacts of the tree | nothing of the new folder, which is outside `testpaths` |
| the same, with `-rs`, on the edited tree, started at 01:34:30 | exit 0; `149 passed, 6 skipped, 4 subtests passed in 109.32s`. Skipped: five tests that need `pdflatex`, one whose external inputs are not on this machine | the same, after the edits | the same; not a hosted run |
| a script of this task: `pi_upper` of the note in exact rationals against `pi` | exit 0; `pi_upper - pi = 2.2550e-45`; `pi_upper > pi: True` | the corrected sentence of Section 4.2 | |
| `gh run list --commit 55a60a7…` and `gh run view 50933382958` (read only) | two runs of the workflow `CI`, `50922884418` (push of the branch) and `50933382958` (push to `main`), both `success`; every step of the second succeeded | hosted CI exists for the exact commit | it does not run the tests or the verifier of the new folder; no hosted run exists for the edits of this task |
| a script that resolves every relative link and in-file anchor of the edited files and of this folder, and every repository path in backticks | 23 links and anchors resolved on the six files, none broken; the only path reported is the test file of the note, which the note and this file write relative to the folder of the note | the pointers of the ledger, of `CURRENT_STATUS.md` and of this dossier resolve | the rendering on GitHub was not opened |
| the negative controls on the full certificate, the seeded checks, the generator, the search of the margin, `verify.py`, the code of the review | not run | | |

The scripts of this task are not kept in the repository.

## Artifact and provenance checks

No artifact is written. Read only:

- artifact path: `research/cstar_gap_certificate_2026-12/cert/gap_n1600.json`
- generating source/command: as recorded in Section 11 of the note; not
  run again
- generation commit: `55a60a7`
- schema/hash: `ringmin-cstar-gap-v1`; sha256 of the stored file equal to
  the note
- independent verifier: `cert/verify_gap_certificate.py`, standard
  library only, run here with `python -I -S`
- reproducibility limitation: the working copy carries the carriage
  return that a checkout with `core.autocrlf=true` adds (sha256
  `a633a609…`); the verifier accepts it, and it was also run on the
  stored bytes

## Failed checks and negative evidence

- no check failed
- first wording corrected before the final read: the record of the
  review said that the review “went through the six points” of Section 9
  of the note; the report addresses them without saying so, and the note
  now says only that. The sentence on the verifier's last output line
  said that it names the ledger; only the text of check V7 does
- left as found, outside what this task edits: the items of the handoff
  of [`TASK_STATUS.md`](TASK_STATUS.md)

## Final diff inspection

Made at 01:37, after the last edit of the three tracked files; this file
was written after it and checked for whitespace.

- `git status --short`: `CURRENT_STATUS.md`,
  `knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md` and
  `research/cstar_gap_certificate_2026-12/NOTE.md` modified; this folder
  untracked; nothing else
- `git diff --numstat`: `38 29 CURRENT_STATUS.md`,
  `96 19 knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md`,
  `127 16 research/cstar_gap_certificate_2026-12/NOTE.md`
- complete `git diff` inspected: yes, the three tracked files
- untracked additions inspected directly: yes, the three files of this
  folder, read in full on disk before the commit
- direct whitespace check for untracked additions: the script above
  (trailing whitespace, tabs, mixed line ends, final newline), no finding
- `git diff --check`: no output, exit 0
- protected paths unexpectedly changed: none. In the folder of the note
  only `NOTE.md` is modified; nothing under
  `research/cstar_structure_2026-12/`; no manuscript, package,
  certificate, verifier, test or roadmap file
- generated files unexpectedly changed: none; the runs used `python -B`
  or `-I -S` and left no file behind

## Residual uncertainty

The lower endpoint is as strong as its premises: ten author-internal
statements, one exact finite check and the global-limit theorem, whose
own entry records that external acceptance is pending. The review of
2026-12-22 is by a session of the same model as the author, is recorded
from its report, and is not the protocol review. No human or external
referee has read the chain. The tests and the verifier runs are local;
no hosted run exists for the edits of this task. The header lines of
`CURRENT_STATUS.md` on tags, arXiv and journals are carried over from
`4e02eb5`.
