# Final delivery: handoff

The task is closed in state READY_FOR_REVIEW. Nothing remains for an agent
to do before the author acts. The last line of [TASK_LOG.md](TASK_LOG.md)
says when this was last true.

## Exact state

| Item | State |
|---|---|
| `main` | contains PR #30 (integration), PR #32 (revision 2) and PR #31 (packages), each merged with a merge commit |
| Tags `paper-ii-sidma-r2`, `paper-i-jogo-r2` | on `f369c5a`; the manuscripts and the packages name them |
| Tags `paper-ii-sidma-r1`, `paper-i-jogo-r1` | on `4f4ed03`; superseded, kept |
| Packages | `submission/`, built from the `-r2` tags; `submission/SHA256SUMS` |
| Superseded PRs | #6, #8, #10, #11, #13–#18, #21, #22 closed with a pointer to #30; #4, #7, #9, #12, #25 marked merged by GitHub |
| Branches | none deleted |

All gates of [PLAN.md](PLAN.md) have evidence in [EVIDENCE.md](EVIDENCE.md).

## What waits for the author

[`submission/AUTHOR_ACTIONS_IT.md`](../../submission/AUTHOR_ACTIONS_IT.md):
approve the two AI-use statements; replace Paper II on arXiv; submit Paper
II to SIDMA; when arXiv:2609.13630v4 is public, replace Paper I on arXiv
and submit it to JOGO.

One thing the author has to know. This task wrote lines about the earlier
editorial history of the manuscripts into this public repository (the
plan, two cover-letter drafts, two stored reports). They are removed from
the current tree and are absent under the `-r2` tags. They remain in the
history of `main` and under the `-r1` tags. Removing them needs a history
rewrite and the deletion of the `-r1` tags, which only the author can
decide.

## If something has to change

A change to either manuscript needs: the edit and its regression test; a
rebuild of the PDFs; a PR to `main` merged with a merge commit; new tags
`-r3` on that merge commit and the new tag name in `numbers.tex` (Paper I),
`main.tex` (Paper II), the two `RELEASE_TAG` constants of the tests and the
package texts; then `python submission/build_packages.py` in a clean
checkout of the new tag and a new `SHA256SUMS`.

## Next atomic task

After the author has replaced arXiv:2609.13630 and the new version is
public, confirm that it is numbered v4, that reference [28] of Paper I
resolves, and record the public version in
`knowledge/PUBLICATION_HISTORY.md`.

## Resume prompt

```text
Ringmin (repository falker47/ringmin): the final delivery of 2026-12-01 is
closed. Read CURRENT_STATUS.md and
ops/TASK-20261201__final_delivery/HANDOFF.md on main. Do only the "Next
atomic task" named there, or the change the author asks for, following "If
something has to change". Fetch with explicit refspecs:
git fetch origin '+refs/heads/*:refs/remotes/origin/*' --tags. Merge
commits only, no squash, no force-push, no tag deletion, no history
rewrite, no upload to arXiv or a journal, no contact with anyone, no
signing of declarations. Do not write anything about earlier journal
decisions on these manuscripts into the repository.
```
