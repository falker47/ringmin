# Final delivery: handoff

A new session continues from this file alone. The last line of
[TASK_LOG.md](TASK_LOG.md) says when it was last true.

## Exact state

| Item | State |
|---|---|
| `main` | `4f4ed03` (PR #30 merged with a merge commit) plus whatever of the steps below is done |
| Tags `paper-ii-sidma-r1`, `paper-i-jogo-r1` | on `4f4ed03`; superseded, kept |
| Branch `delivery/r2` | fixes after the final check: Remark 5.3 pointer, `-r2` tag names, bibliography abbreviations, package texts; to be merged into `main` through a PR with a merge commit |
| Tags `paper-ii-sidma-r2`, `paper-i-jogo-r2` | to be created on the merge commit of `delivery/r2` |
| PR #31, branch `delivery/packages` | holds the packages built from `-r1`; to be updated with packages built from `-r2`, then merged |
| Superseded PRs | closed with a pointer to #30 |

## Gates

All gates of [PLAN.md](PLAN.md) have evidence in [EVIDENCE.md](EVIDENCE.md).
Gate 7 found defects; the fixes are revision 2.

## Remaining steps, in order

1. PR `delivery/r2` → `main`; wait for the hosted checks; merge with a
   merge commit.
2. `git tag -a paper-ii-sidma-r2` and `git tag -a paper-i-jogo-r2` on that
   merge commit; push; check that the links of both manuscripts return 200.
3. On `delivery/packages`: merge `main`, delete the built files, rebuild in
   a clean checkout of the `-r2` tag with
   `python submission/build_packages.py --output-dir <empty dir>`, copy the
   four folders into `submission/`, regenerate `submission/SHA256SUMS`
   (`git add -f submission/p2_sidma/figures`), push, wait for the hosted
   checks of PR #31, merge with a merge commit.
4. Confirm in a fresh clone of `main` that `sha256sum -c SHA256SUMS` passes
   and that a rebuild from the `-r2` tag reproduces the files.
5. Final report in Italian (ESEGUITO / VERIFICATO / PROPOSTO / BLOCCATO,
   PROSSIMA AZIONE, Todoist block). It must say that lines about the
   earlier editorial history of the manuscripts were written into this
   public repository by this task, are removed from the current tree, and
   remain in the history of `main` and under the `-r1` tags.

## Resume prompt

```text
Continue the Ringmin final delivery (repository falker47/ringmin). Read
ops/TASK-20261201__final_delivery/HANDOFF.md, EVIDENCE.md and the last
entries of TASK_LOG.md on main (or on delivery/r2 if it is not merged),
then do the first step of "Remaining steps" that is not done, and the ones
after it in order. Fetch with explicit refspecs:
git fetch origin '+refs/heads/*:refs/remotes/origin/*' --tags. Merge
commits only, no squash, no force-push, no tag deletion, no history
rewrite, no upload to arXiv or a journal, no contact with anyone, no
signing of declarations. Do not write anything about earlier journal
decisions on these manuscripts into the repository. Run tests with
PYTHONPATH=src and the runtime's own python.exe. Keep TASK_LOG.md and this
file current, commit and push after each step.
```
