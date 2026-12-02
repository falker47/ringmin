# Final delivery: handoff

The task is closed in state READY_FOR_REVIEW. Nothing remains for an agent
to do before the author acts. The last line of [TASK_LOG.md](TASK_LOG.md)
says when this was last true.

## Exact state

| Item | State |
|---|---|
| `main` | contains PR #30 (integration), PR #32 (revision 2) and PR #31 (packages), each merged with a merge commit |
| Tags `paper-ii-sidma-r2`, `paper-i-jogo-r2` | on `368d173`. Paper I, its two packages and the public arXiv:2609.13630v4 name them |
| Tag `paper-ii-sidma-r3` | on `bec5184`, the merge commit of pull request #33; the SIDMA manuscript of Paper II and its package name it |
| Tags `paper-ii-sidma-r1`, `paper-i-jogo-r1` | deleted in the history rewrite that the author authorized |
| Packages | `submission/`: `p2_sidma/` built from `paper-ii-sidma-r3` with `--only p2-sidma`, the other three from the `-r2` tags; `submission/SHA256SUMS` |
| Superseded PRs | #6, #8, #10, #11, #13–#18, #21, #22 closed with a pointer to #30; #4, #7, #9, #12, #25 marked merged by GitHub |
| Branches | `integration/final-delivery`, `delivery/r2`, `delivery/packages` deleted in the same rewrite; no other branch deleted |

All gates of [PLAN.md](PLAN.md) have evidence in [EVIDENCE.md](EVIDENCE.md).

## What waits for the author

[`submission/AUTHOR_ACTIONS_IT.md`](../../submission/AUTHOR_ACTIONS_IT.md):
approve the two AI-use statements; submit Paper II to SIDMA; replace Paper
I on arXiv and submit it to JOGO. The Paper II replacement is done:
arXiv:2609.13630v4 is public.

One thing the author has to know. Notes meant only for the author were
written into this public repository by this task and later removed, first
from the tree and then from the history of `main` (see EVIDENCE.md).
GitHub still serves the old commits by hash and on the pages of PRs #30,
#31 and #32. Removing those needs a request to GitHub Support from the
author's account.

## If something has to change

A change to either manuscript needs: the edit and its regression test; a
rebuild of the PDFs; a PR to `main` merged with a merge commit; new tags
`-r3` on that merge commit and the new tag name in `numbers.tex` (Paper I),
`main.tex` (Paper II), the two `RELEASE_TAG` constants of the tests and the
package texts; then `python submission/build_packages.py` in a clean
checkout of the new tag and a new `SHA256SUMS`.

## Next atomic task

Done on 2026-12-02: arXiv:2609.13630v4 is public and recorded in
`knowledge/PUBLICATION_HISTORY.md`.

Next: after the author has replaced arXiv:2607.28654 and the new version is
public, confirm that it is numbered v5 and that its metadata are those of
`submission/arxiv_p1_v5/`, and record the public version in the same
ledger.

## Resume prompt

```text
Ringmin (repository falker47/ringmin): the final delivery of 2026-12-01 is
closed. Read CURRENT_STATUS.md and
ops/TASK-20261201__final_delivery/HANDOFF.md on main. Do only the "Next
atomic task" named there, or the change the author asks for, following "If
something has to change". Fetch with explicit refspecs:
git fetch origin '+refs/heads/*:refs/remotes/origin/*' --tags. Merge
commits only, no squash, no force-push, no tag deletion, no history
rewrite unless the author authorizes it again, no upload to arXiv or a journal, no contact with anyone, no
signing of declarations. Do not write anything about earlier journal
decisions on these manuscripts into the repository.
```
