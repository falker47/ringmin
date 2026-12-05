# Task Log

Append entries; do not erase failed attempts or contradictory evidence.

## 2026-12-05 10:30 — Startup

- repository HEAD: `34a73ae` on `main`, clean; branch `delivery/r4` created
  from it.
- files read: `AGENTS.md`, `CURRENT_STATUS.md`, the revision 3 commits
  `7ee8f27`, `bec5184`, `34a73ae`, `sections/rate.tex`, `sections/law.tex`,
  `check.py`, the Paper II tests, `build.py`, `build_packages.py`, the
  `arxiv_p2_v4/` and `p2_sidma/` package texts, `PUBLICATION_HISTORY.md`,
  the rate entry of `GLOBAL_BOUNDS_ASYMPTOTICS.md`.
- task mode: STRICT (paper text, release tag, arXiv record).
- expected delta: seven sentence-level edits proposed for Section 5 after a
  line-by-line check of that section made in another session; each to be
  rechecked here from scratch before it enters.

## 2026-12-05 10:40 — Recheck of the proposed sentences

- action: hand derivation of each sentence against the proof as written and
  the definitions of Sections 2–3; exact simulations in
  [`checks/`](checks/).
- result: all seven sentences correct. Details and the hand proof of the
  example are in [`EVIDENCE.md`](EVIDENCE.md).
- side observation: for the law of the new example the largest difference
  `b_n - nE` among `2 <= n <= 5000` is at `n = 2` (`47M/200`), larger than
  the `7M/40` the remark quotes at `n = 10`; the remark's sentence stays
  true as written.

## 2026-12-05 10:50 — Edits and builds

- `rate.tex`: the seven sentences, verbatim. `main.tex`: tag `-r4`.
- `check.py`: R1 asserts `T = ceil(n/r)`; R5 added. Test added.
- `build.py`: `main.pdf` 14 pages, supplement byte for byte unchanged.
- `build_packages.py --only p2`: `p2_sidma/` and `arxiv_p2_v5/`; arXiv
  supplement equal to that of v4.

## 2026-12-05 11:30 — Independent review, first report

- action: a Claude agent with a fresh context received the diff of
  `rate.tex` and `check.py` against `main`, the article sources and a list
  of questions, not the conclusions of this task.
- result: every changed sentence correct; ACCEPT WITH CHANGES: name the
  halved weights, cite the second fact of the cost step, justify the
  example's spans, say in `check.py` what rests on the hand proof.
- decision: the author chose to apply the changes.

## 2026-12-05 11:50 — Additions and rebuild

- `rate.tex`: the additions in the wording the review asked for (rows 4a,
  8a–8c of `EVIDENCE.md`). `check.py`: docstring, the case `t = 1`,
  `(b_n+M)/n >= 53M/400` for `2 <= n <= 2000`. Test updated.
- `build.py` and `build_packages.py --only p2` again; `SHA256SUMS`
  regenerated, 23 of 23 OK.
- `checks/compare_positions.py`: a 0.2 pt tolerance for rounding of the
  reported origin and digit-only leftovers counted as line numbers; exit 0.

## 2026-12-05 12:10 — Independent review, second report

- the same agent received the new diff: all three changes resolved;
  ACCEPT. Both reports in [`reviews/REVIEW_R4.md`](reviews/REVIEW_R4.md).
- `MATH_DIFF.md`, `REPLACEMENT_NOTE.md`, `EVIDENCE.md`, `CURRENT_STATUS.md`
  updated with the additions and the new hashes.

## 2026-12-05 12:40 — Pull request, merge, tag, build from the tag

- commit `24a59fe` on `delivery/r4`, pushed; pull request #34; merged with
  a merge commit, `7bbb774`; annotated tag `paper-ii-sidma-r4` on it,
  pushed. No force-push.
- the two hosted `test` jobs had not finished at the merge; the local suite
  had passed. Recorded as not checked in `EVIDENCE.md`.
- clean clone of the tag, `build_packages.py --only p2`: ten files equal to
  the tracked ones by SHA-256.
- arXiv: `https://arxiv.org/user` in the author's Chrome shows the login
  page; the replacement waits for the author to log in.

## 2026-12-05 11:25 — Correction of the times above

- the times in the headings of this log were written by estimate. The four
  entries headed 11:30, 11:50, 12:10 and 12:40 are later than the real
  ones: everything they record happened before 11:25 (Europe/Rome), the
  time of commit `c4244bb`. Commit `24a59fe` and the merge `7bbb774` are
  of 11:22. The order of the entries is right. Later headings take the
  time from the clock.

## 2026-12-05 13:24 — arXiv replacement up to the final click

- the author logged in; Replace on `2609.13630` opened `submit/8480306`.
  Only the v5 tarball uploaded; arXiv compiled it (14 pages); its preview
  PDF has the text of the package PDF apart from the stamp.
- failure: arXiv refused the comments, 455 characters against a limit of
  400. `COMMENTS.txt` shortened to 398 characters; the field filled from it.
- stopped before Submit and showed the author the fields and the
  comparison.

## 2026-12-05 13:47 — Submission and records

- on the author's yes, Submit; status “submitted”, awaiting announcement.
- hosted checks read: all passed, including the two `test` jobs that were
  running at the merge.
- `PUBLICATION_HISTORY.md`, `CURRENT_STATUS.md`, `AUTHOR_ACTIONS_IT.md`,
  `SUBMIT_HERE.md` and `EVIDENCE.md` record v5 as submitted, not public.
