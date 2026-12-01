# Final delivery: handoff

A new session continues from this file alone. The table is updated at each
step; the last line of [TASK_LOG.md](TASK_LOG.md) says when.

## Exact state

| Item | State |
|---|---|
| `main` | `c26400b` until PR #30 is merged |
| PR #30 | `integration/final-delivery` → `main`, open; merge it with a merge commit once every hosted check passes |
| `fable/final-p1` | `1fe5651`, pushed, merged into the integration branch |
| `fable/final-p2` | `11f8703`, pushed, merged into the integration branch |
| Also merged into the integration branch | `ea59847` (PR #25), `0d08e13` (public arXiv versions), `201164c` (PR #16), `b9b4b49` (PR #17) |
| Tags | not created yet: `paper-ii-sidma-r1`, `paper-i-jogo-r1` |
| Packages | texts in `submission/` are committed; PDFs and archives are not built into it yet |
| Superseded PRs | still open: #4, #6–#18, #21, #22, #25 |

## Gates

| Gate | State |
|---|---|
| 1 Orientation | done |
| 2a Rate theorem review | done: ACCEPT, in the SIDMA draft |
| 2b Seam law review | done: ACCEPT, remark in the JOGO draft |
| 3a Suites and verifiers | done on both heads and on the integrated tree |
| 3b From-scratch rechecks | done |
| 3c Bibliography and links | done; 21 new references source-checked |
| 4 Editor-facing pass | done; fixes applied, the rest in `submission/VOICE_NOTES.md` |
| 5 Integration | merges done and pushed; hosted CI on PR #30 pending; merge to `main`, tags and closing of superseded PRs not done |
| 6 Packages | texts done; binaries wait for the tags |
| 7 Final check by a fresh agent | not started |

## Remaining steps, in order

1. Wait for the hosted checks of PR #30 (`gh pr checks 30`). If one fails,
   fix the cause without weakening a test or a verifier; otherwise stop and
   report.
2. `gh pr merge 30 --merge` (merge commit, never squash).
3. On the merge commit of `main`: `git tag -a paper-ii-sidma-r1` and
   `git tag -a paper-i-jogo-r1`, push both tags. Check that every link of
   the two manuscripts resolves (`https://github.com/falker47/ringmin/tree/<tag>/...`).
4. Check that every SHA cited in the manuscripts and in the public arXiv
   versions is an ancestor of `main`: `6c16af4`, `d93fca9`, `6157a64`,
   `e99cbd6`, `b70e280`, `7dcad4f`, `4b3721d`, `0d08e13`, `3beb8d7`,
   `201164c`, `b9b4b49`, `ea59847`.
5. In a clean checkout of the tag run
   `python submission/build_packages.py --output-dir <empty dir>` and copy
   the four folders into `submission/` on a new branch from `main`; add a
   `SHA256SUMS` file; PR, hosted CI, merge commit.
6. Close the superseded PRs with a comment that links PR #30. PRs whose
   base is `main` and whose head is now an ancestor of `main` are marked
   merged by GitHub; comment only.
7. Final check by a fresh agent: rebuild from the tags, compare PDFs by
   `pdftotext -layout` with whitespace removed, check links, compare the
   packages with the journals' current instructions. Record it in
   `reviews/FINAL_CHECK.md` and in EVIDENCE.md.
8. Final report in Italian (ESEGUITO / VERIFICATO / PROPOSTO / BLOCCATO,
   PROSSIMA AZIONE, Todoist block).

## Resume prompt

```text
Continue the Ringmin final delivery (repository falker47/ringmin). Read
ops/TASK-20261201__final_delivery/HANDOFF.md, PLAN.md, EVIDENCE.md and the
last entries of TASK_LOG.md on branch integration/final-delivery (or on
main if PR #30 is merged), then do the first step of "Remaining steps" that
is not done, and the ones after it in order. Fetch with explicit refspecs:
git fetch origin '+refs/heads/*:refs/remotes/origin/*' --tags. Keep the
authorizations and prohibitions of PLAN.md: merge commits only, no squash,
no force-push, no upload to arXiv or a journal, no contact with anyone, no
signing of declarations. Run tests with PYTHONPATH=src and the runtime's
own python.exe. Keep TASK_LOG.md and this file current, commit and push
after each step.
```
