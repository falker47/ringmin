# Task Status

```text
task=TASK-20261209__paper_i_r3_tag_rebuild
mode=STRICT
state=READY_FOR_REVIEW
started_at=2026-12-09
updated_at=2026-12-09
release_tag=paper-i-jogo-r3 (annotated, object 48d0e66, on commit 55d16bf)
```

## Objective

Rebuild both Paper I packages from a clean clone of the release tag
`paper-i-jogo-r3` and decide, file by file and by SHA-256, whether they are
byte-identical to the tracked packages `submission/p1_jogo/` and
`submission/arxiv_p1_v5/`.

## Scientific or engineering question

Engineering only. Do the ten files that
`python submission/build_packages.py --only p1` writes from the tagged
sources have the digests that `submission/SHA256SUMS` records at the tag?
No mathematical claim is made or changed.

## In scope

- the tag `paper-i-jogo-r3`: its existence on the remote, the commit it
  names, and, on the author's instruction given in this task, its creation
  and push;
- a clone of the tag outside the working tree, the build of the two Paper I
  packages from it, the comparison with `submission/SHA256SUMS`,
  `sha256sum -c` in `submission/` of the clone, and
  `tests/test_journal_p1_jogo.py` in the clone;
- this dossier, `knowledge/PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`;
- the five texts that told the author to create the tag, now that it
  exists: `README.md`, `submission/AUTHOR_ACTIONS_IT.md`,
  `submission/p1_jogo/SUBMIT_HERE.md`,
  `submission/arxiv_p1_v5/SUBMIT_HERE.md`,
  `submission/arxiv_p1_v5/REPLACEMENT_NOTE.md`.

## Out of scope

- the manuscript, its PDF, the built package files and
  `submission/SHA256SUMS`: read and compared, not written;
- the Paper II packages: checked only as lines of `SHA256SUMS`;
- the arXiv replacement and the journal submission, which are the author's;
- a GitHub release or a Zenodo version made from the tag;
- the full test suite and the verifiers of Section 10, run in the task that
  prepared revision 3.

## Expected delta

Three new files in this folder; the tag row and the revision 3 paragraph of
`knowledge/PUBLICATION_HISTORY.md`; `CURRENT_STATUS.md` rewritten for this
task; one clause of `README.md`; the sentences of the four `submission/`
texts that asked for the tag. No file under `paper_assets/` and no built
file under `submission/` changes.

## Protected paths potentially affected

- `submission/p1_jogo/` and `submission/arxiv_p1_v5/`: only `SUBMIT_HERE.md`
  (both) and `REPLACEMENT_NOTE.md` change, and only the sentence on the
  tag. The ten built files and `SHA256SUMS` must stay as tagged; checked by
  `sha256sum -c` after the edits.
- `README.md` and `knowledge/PUBLICATION_HISTORY.md`: public statements on
  the release tag; each new statement is backed by a row of
  [`EVIDENCE.md`](EVIDENCE.md).
- the remote: one new tag, no branch moved, no force-push.

## Completion gates

- [x] tag on the remote and the commit it names read back with
  `git ls-remote`
- [x] clone of the tag, build of the Paper I packages, exit code 0
- [x] ten built files equal to their lines of `SHA256SUMS` at the tag
- [x] `sha256sum -c SHA256SUMS` in `submission/` of the clone, 23 lines OK
- [x] `tests/test_journal_p1_jogo.py` in the clone, 7 passed
- [x] claims classified (engineering facts only)
- [x] durable memory updated (`PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`)
- [x] `git status --short` and the complete diff inspected, new files read
  in full, whitespace checks passed
- [x] no built or generated file changed
- [x] state set to `READY_FOR_REVIEW`

## Blockers

None.

## Handoff

The tag `paper-i-jogo-r3` exists on the remote on commit `55d16bf`, the
head of `main` when it was made. The two Paper I packages built from a
clean clone of the tag are byte-identical to the tracked ones: ten files,
ten equal digests. Not covered: a build on another machine or TeX
distribution, arXiv's and Editorial Manager's compilation, the hosted CI of
`55d16bf`. The tagged tree itself still carries the five texts that ask for
the tag; `main` no longer does.

Next atomic task: once the author has submitted the arXiv replacement of
2607.28654 (v5) from `submission/arxiv_p1_v5/`, compare the PDF that arXiv
compiles and the metadata of the submission with the package.
