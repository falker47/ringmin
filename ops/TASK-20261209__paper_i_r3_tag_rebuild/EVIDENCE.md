# Evidence

## Environment

```text
repository_head=55d16bfb6e56a742f780e94bc79d31919ef5588d (main, and the commit of the tag)
platform=Windows 11 Home 10.0.26300, Git Bash, git 2.45.1.windows.1, core.autocrlf=true
python=3.14.3 (the interpreter's own python.exe), pytest 9.0.2
tex=pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025, TinyTeX), bibtex from the same tree
poppler=25.12.0 (pdfinfo -v)
dependency_source=other (the packages already installed for that interpreter; PYTHONPATH=src for the tests)
task_mode=STRICT
```

Every command below was run in this task, on this machine. Nothing here is
a hosted result.

## Claim ledger

| Claim | Classification | Evidence | Independent? | Limitation |
|---|---|---|---|---|
| The annotated tag `paper-i-jogo-r3` (object `48d0e66de2a5761c3f0f3aa192e5cdd1f4414ecf`) is on the remote and names commit `55d16bfb6e56a742f780e94bc79d31919ef5588d`, the head of `main` when it was made | engineering fact | `git ls-remote origin`, read after the push | read from the remote, not from the local repository | true at the time of the reading; says nothing about a later move of the tag |
| The two Paper I packages built from a clean clone of the tag are byte-identical to the tracked ones: ten files, ten equal SHA-256 digests | engineering fact | the table of digests below; `sha256sum -c`; `cmp` against the tracked files of the clone | the build is the repository's own script; the digests are computed by `sha256sum`, outside it | same machine and TeX installation as the build that produced the tracked files |
| At the tag, all 23 lines of `submission/SHA256SUMS` match the tracked files | engineering fact | `sha256sum -c SHA256SUMS` in `submission/` of the clone | `sha256sum` | none within its scope |
| `tests/test_journal_p1_jogo.py` passes at the tag | engineering fact | 7 passed | production-coupled: the tests of the repository | one test file, not the suite |

No mathematical claim is made or changed by this task.

## Commands and checks

| Command/check | Exit/result | What it checks | What it does not check |
|---|---|---|---|
| `git ls-remote origin refs/tags/paper-i-jogo-r3`, at the start | exit 0, no line; `main` at `60813d4` | the tag was not on the remote | — |
| `git clone --branch main --depth 1 https://github.com/falker47/ringmin.git` into an empty folder, then `python submission/build_packages.py --output-dir <empty folder> --only p1`, then the ten Paper I lines of `SHA256SUMS` with `sha256sum -c` | HEAD `55d16bf`, tree `e25fae5`; build exit 0, `PDF pages=31 pdflatex_passes=3 bibtex_runs=1 unresolved=0 max_overfull_pt=0 overfull_above_1pt=0`, `arxiv_p1_standalone_pages` 31, `p1_jogo_pages` 31; ten OK | the commit reproduces its tracked Paper I packages, before any tag names it | nothing about the tag |
| `git tag -a paper-i-jogo-r3 -m "Paper I, JOGO manuscript, revision 3" 55d16bf…`, `git push origin refs/tags/paper-i-jogo-r3` | `* [new tag] paper-i-jogo-r3 -> paper-i-jogo-r3` | — | — |
| `git ls-remote origin refs/tags/paper-i-jogo-r3 'refs/tags/paper-i-jogo-r3^{}' refs/heads/main` | `48d0e66…` for the tag, `55d16bf…` for its peeled commit and for `main` | the tag is on the remote, annotated, on the head of `main` | — |
| `git clone --branch paper-i-jogo-r3 --depth 1 https://github.com/falker47/ringmin.git` into a second empty folder | detached HEAD `55d16bf`, tree `e25fae5`, `git describe --tags --exact-match` prints `paper-i-jogo-r3`, `git status --short` empty | the clone is the tagged tree | — |
| `python submission/build_packages.py --output-dir <empty folder> --only p1` in that clone, with poppler's folder added to `PATH` | exit 0; the same line and the same two page counts as above; ten files written; `git status --short` of the clone still empty | the tagged sources build, with no unresolved reference and no overfull box above one point; the script writes nothing in the checkout | the build of another machine or TeX distribution |
| SHA-256 of each built file against its line of `git show paper-i-jogo-r3:submission/SHA256SUMS` | ten equal, table below | byte identity of the built files with the recorded digests | — |
| `cmp` of each built file with the tracked file of the clone | ten equal | byte identity with the tracked files themselves | — |
| `sha256sum -c SHA256SUMS` in `submission/` of the clone | exit 0, 23 lines OK | the tracked files at the tag are those of the digest list, for both papers | how the Paper II files were built |
| `python -m pytest tests/test_journal_p1_jogo.py` in the clone, `PYTHONPATH=src` | exit 0, `7 passed in 4.01s` | the regression test of the manuscript against its reviewed sources, the build guard and the single-source upload, at the tag | the other test files |
| `git cat-file -t` at the tag for `research/seam_onset_certificate`, `paper_assets/general_radii`, `paper_assets/general_radii/verify_radii_certificate.py`, `paper_assets/general_radii/certificates` | tree, tree, blob, tree; 24 JSON files in the last, 12 `linear_NN` and 12 `quadratic_NN` | the paths that Remark 5.3 and Section 10 name exist at the tag | the verifiers were not run here |
| `curl` on `https://github.com/falker47/ringmin/tree/paper-i-jogo-r3` and on `…/releases/tag/paper-i-jogo-r3` | HTTP 200 for both | the tag's pages are served | — |
| `sha256sum -c SHA256SUMS` in `submission/` of the working tree, after the edits of this task | exit 0, 23 lines OK | the edits touched no built file | — |

## Artifact and provenance checks

- artifact paths: `submission/p1_jogo/` (`main.pdf`, `latex_source.zip`,
  `Fig1.pdf` to `Fig6.pdf`) and `submission/arxiv_p1_v5/` (`main.pdf`,
  `arxiv_p1_v5_source.tar.gz`). Not rewritten by this task
- generating source/command: `python submission/build_packages.py --output-dir <empty folder> --only p1`
  from the root of a clone of the tag
- input/version: tag `paper-i-jogo-r3`, tree `e25fae59adf800fa778b6b2d3161ae8236411636`
- generation commit: `55d16bfb6e56a742f780e94bc79d31919ef5588d`
- schema/hash: `submission/SHA256SUMS` at the tag (blob `dbeac52`, the same
  blob as on `main`)
- independent verifier: `sha256sum` and `cmp`
- reproducibility limitation: the script fixes `SOURCE_DATE_EPOCH` and the
  archive metadata, so the result does not depend on the time of the
  build; it was not tried with another TeX distribution

| File | SHA-256, built from the tag | Line of `SHA256SUMS` at the tag |
|---|---|---|
| `p1_jogo/main.pdf` | `4307f863eca14ee1506e4fe4f63c200134dc309588e26d385b2c5dcfbc0bbbf4` | equal |
| `p1_jogo/latex_source.zip` | `2f6a62105000ab79362ee1d85ebb80045882feb2b1af6626f79caa1500bfb61f` | equal |
| `p1_jogo/Fig1.pdf` | `56bd1bf168c41bb958bdc5f5eecc32c1cc11eb55439c06b9e940c076f7d884a4` | equal |
| `p1_jogo/Fig2.pdf` | `2c62cde67ae94c0934a393c196c6126466ccb9637d3993b9ffa7ba85fac562c3` | equal |
| `p1_jogo/Fig3.pdf` | `cf32ba005067f8298ecf99ee29f5ccc0026cc8d12f66309b72958f802e951e9a` | equal |
| `p1_jogo/Fig4.pdf` | `9318ed70e5a46f150e29a770aa2683f7bc86c7366bc0d149bac9b0c8e701d15f` | equal |
| `p1_jogo/Fig5.pdf` | `10818bdee83bd9edc7f8f8f5929dad0bd609ce14120f37711d442de2db4e8c18` | equal |
| `p1_jogo/Fig6.pdf` | `98299cd045545272a8627e2b14a0eef9f8649ed1fe202cb8adb1c9fc2c373035` | equal |
| `arxiv_p1_v5/main.pdf` | `4307f863eca14ee1506e4fe4f63c200134dc309588e26d385b2c5dcfbc0bbbf4` | equal |
| `arxiv_p1_v5/arxiv_p1_v5_source.tar.gz` | `b805bd7c0a6809b068b3e8152e5f15413b8635ebe8ffc9ad878a88e2a3778735` | equal |

The two `main.pdf` have one digest: the arXiv source compiles to the same
bytes as the journal source.

## Failed checks and negative evidence

- At the start of the task the tag was not on the remote, and `main` was at
  `60813d4`. The task stopped there. Before the author asked for the tag,
  `main` had moved to `55d16bf`, which rebuilt both Paper I packages. The
  tag is on `55d16bf`; the packages of `60813d4` are not the tracked ones
  any more and were not rebuilt.
- No digest differed in either build.

## Final diff inspection

- `git status --short`: five modified texts, two modified records, one new
  folder with three files; nothing else
- complete `git diff` inspected: yes, seven files
- untracked additions inspected directly or with a no-index diff: the three
  files of this folder, read in full
- direct whitespace check for untracked additions: no trailing blank, no
  tab, final newline present
- `git diff --check`: no output
- protected paths unexpectedly changed: none. `paper_assets/` has no
  change; under `submission/` only the sentences on the tag in three
  texts and in the author's list
- generated files unexpectedly changed: none; `sha256sum -c SHA256SUMS` in
  the working tree gives 23 lines OK after the edits

## Residual uncertainty

- The build that produced the tracked packages and the two builds of this
  task ran on one machine with one TeX installation. Byte identity on
  another distribution was not tried.
- arXiv's compilation of the tarball and Editorial Manager's compilation
  of the source were not tried.
- The hosted CI runs of `55d16bf` were not read.
- The full test suite and the verifiers that Section 10 names were not run
  at the tag in this task; their last recorded runs are in the
  [dossier of revision 3](../TASK-20261209__paper_i_jogo_r3/EVIDENCE.md).
- The tagged tree keeps the five texts that ask the author to create the
  tag. They are not part of the built packages.
- The tag carries the short message of `submission/AUTHOR_ACTIONS_IT.md`,
  not the longer form of `paper-i-jogo-r2` with the list of cited paths.
