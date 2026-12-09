# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

Times are local (UTC+1). The times of the builds are those printed by the
commands, and the time of the tag is its tagger time; the first two
entries were not timed and are bounded by the events on either side.

## 2026-12-09, between 22:30 and 23:35 — Startup, tag missing, stop

- repository HEAD: `60813d4`, equal to `origin/main`
- working-tree state: clean
- task mode: STRICT
- `git ls-remote origin refs/tags/paper-i-jogo-r3`: no line, exit code 0.
  `git ls-remote --tags origin` lists `paper-i-jogo-r2` and
  `paper-ii-sidma-r2` to `-r4`; no local tag `paper-i-jogo-r3` either
- result: the task stopped here, as its brief asked, with nothing cloned,
  built or written. The time is not recorded more closely: after the start
  of the session (22:30) and before commit `55d16bf` (23:35:53)

## 2026-12-09, between 23:36 and 23:50 — The author asks this task to create the tag

- the author's answer to the report above, in this session: create the tag
  here. `AGENTS.md` Section 3 leaves tag creation to an explicit
  authorization of the author; this is it, for this one tag
- `main` had moved in the meantime: `55d16bf`, "paper I: revision 3, the
  author's choices on the earlier drafts", pushed, changes `main.tex`, the
  PDF, both Paper I packages and `SHA256SUMS`. A tag on `60813d4` would
  have named packages that are no longer the tracked ones. Working tree
  clean; the two other sessions on this folder idle
- files read: `AGENTS.md`, `PROJECT_KNOWLEDGE.md`, `CURRENT_STATUS.md`,
  `knowledge/PUBLICATION_HISTORY.md` (section of 2026-12-01),
  `submission/AUTHOR_ACTIONS_IT.md`, `submission/build_packages.py`,
  `submission/SHA256SUMS`, the three templates, the messages of the earlier
  release tags
- expected delta: as in [`TASK_STATUS.md`](TASK_STATUS.md)
- known risk: a published tag is not moved afterwards. Decision: build from
  a clean clone of `55d16bf` first, and tag only if the ten digests match

## 2026-12-09 23:52 — Build from a clone of `main`, before the tag

- `git clone --branch main --depth 1 https://github.com/falker47/ringmin.git`
  into an empty folder outside the working tree: HEAD `55d16bf`, tree
  `e25fae5`
- `python submission/build_packages.py --output-dir <empty folder> --only p1`,
  23:52:24 to 23:52:32: exit code 0, 31 pages, ten files
- the ten files against the ten Paper I lines of `SHA256SUMS`: ten OK
- interpretation: commit `55d16bf` reproduces its tracked Paper I packages

## 2026-12-09 23:53 — Tag created and pushed

- `git tag -a paper-i-jogo-r3 -m "Paper I, JOGO manuscript, revision 3" 55d16bfb6e56a742f780e94bc79d31919ef5588d`,
  the command and message of `submission/AUTHOR_ACTIONS_IT.md` Section 3,
  with the commit written out; made only after checking that the local
  HEAD and `origin/main` were both `55d16bf` and that the remote had no
  such tag. Tagger time 23:53:08
- `git push origin refs/tags/paper-i-jogo-r3`: `* [new tag]`. No branch
  pushed, no force
- `git ls-remote origin`: tag object `48d0e66`, peeled to `55d16bf`;
  `refs/heads/main` at `55d16bf`

## 2026-12-09 23:53 — Build from a clone of the tag, comparison, tests

- `git clone --branch paper-i-jogo-r3 --depth 1 https://github.com/falker47/ringmin.git`
  into a second empty folder: detached HEAD `55d16bf`, tree `e25fae5`,
  `git describe --tags --exact-match` prints `paper-i-jogo-r3`
- the same build command, 23:53:23 to 23:53:31: exit code 0, 31 pages, ten
  files; the clone has no change afterwards
- each of the ten files against its line of `submission/SHA256SUMS` at the
  tag: ten equal, digests in [`EVIDENCE.md`](EVIDENCE.md)
- `sha256sum -c SHA256SUMS` in `submission/` of the clone: 23 lines OK
- `python -m pytest tests/test_journal_p1_jogo.py` in the clone with
  `PYTHONPATH=src`: 7 passed in 4.01 s
- the paths that Remark 5.3 and Section 10 name at the tag exist in its
  tree; the tag's page on GitHub answers HTTP 200
- claim status: engineering facts, local

## 2026-12-09 23:57 — Records and handoff

- `knowledge/PUBLICATION_HISTORY.md`: the tag, its commit and the result of
  the rebuild. `CURRENT_STATUS.md` rewritten for this task
- the five texts that asked the author to create the tag now say that it
  exists: `README.md`, `submission/AUTHOR_ACTIONS_IT.md`, the two
  `SUBMIT_HERE.md` of Paper I, `REPLACEMENT_NOTE.md`. The copies inside the
  tagged tree keep the request; a tag is not moved for that
- `sha256sum -c SHA256SUMS` in `submission/` of the working tree after the
  edits: 23 lines OK
- final state: `READY_FOR_REVIEW`
- unresolved items: none within this task; what was not checked is in
  [`EVIDENCE.md`](EVIDENCE.md)
- exactly one next atomic task: once the author has submitted the arXiv
  replacement of 2607.28654 (v5) from `submission/arxiv_p1_v5/`, compare
  the PDF that arXiv compiles and the metadata of the submission with the
  package
