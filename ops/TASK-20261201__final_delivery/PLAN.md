# Final delivery: plan

```text
task=TASK-20261201__final_delivery
mode=STRICT
started=2026-12-01
integration_branch=integration/final-delivery (from main @ c26400b)
paper_i_work_branch=fable/final-p1 (from review/p1-square-radii @ 9c973a8)
paper_ii_work_branch=fable/final-p2 (from review/p2-square-radius-project @ b999f9f)
```

## Objective

Two journal-ready submission packages (Paper I for the Journal of Global
Optimization, Paper II for SIAM J. Discrete Math.) and two arXiv replacement
packages (Paper II v4, Paper I v5), verified, merged into `main` and tagged.
The author uploads, signs and submits; nothing here does that.

## Author authorizations for this run

They override AGENTS.md Sections 2 and 3 for this run only: several
sequential tasks in one run; merging PRs, resolving conflicts in merge
commits, merging to `main`, annotated tags, closing superseded PRs with a
pointer comment.

Still forbidden: force-push, rebase of shared branches, history rewriting,
branch deletion, squash merges of anything whose SHAs are cited, Zenodo or
other account setup, any arXiv or journal upload, any contact with editors
or other people, signing declarations, changing what the public arXiv
versions claim other than by preparing replacement packages.

Venues, as chosen by the author: Journal of Global Optimization (Paper I),
SIAM Journal on Discrete Mathematics (Paper II).

## State found on 2026-12-01

- The local clone was shallow; full history fetched. `main` = `c26400b`.
- Paper I line: `main` ← #12 `codex/p1-integrated-draft` (`040d301`) ← #14
  `codex/p1-jogo-format` (`97ac1b7`, contains merged #20) ← #21
  `review/p1-square-radii` (`9c973a8`, contains merged #23, #26, #28).
  29 commits ahead of `main`, 0 behind.
- Paper II line: `main` ← #4 `codex/paper-ii-journal-candidate` (`7d25722`)
  ← #11 `codex/p2-integrated-draft` (`7dcad4f`) ← #13 `codex/p2-sidma-format`
  (`5aec65c`) ← #15 `codex/p2-sidma-referee` (`b70e280`) ← #18
  `codex/p2-sidma-major-revision` (`11cebb7`, contains merged #19) ← #22
  `review/p2-square-radius-project` (`b999f9f`, contains merged #24, #27,
  #29). It forks from `75a2f44`, one commit before `main`: 34 commits ahead
  of `main`, 1 behind.
- Side PRs whose heads are ancestors or siblings of the lines: #6, #7, #8,
  #9, #10 (earlier components), #16 and #17 (independent checks, based on
  #15). Whether each is contained in a line head is checked in step 5.
- #25 `fable/research-sprint` (`ea59847`): one commit on `main`, new files
  under `research/fable_sprint_2026-11/` only.
- Hosted CI on #21, #22, #25 heads: all checks pass (inspected with
  `gh pr checks`).
- Commit `e99cbd6` exists and is contained in the Paper II line head.
- Tags `paper-ii-sidma-r1` and `paper-i-jogo-r1` do not exist.
- No Docker and no Tectonic on this machine. Local TeX is TinyTeX, TeX Live
  2025, pdfTeX 1.40.28.
- The `ringmin` package installed in the user's Python is an editable
  install of another directory. Every test run here sets `PYTHONPATH=src`
  in the checkout under test and uses the runtime's own `python.exe`.

## Gates

| # | Gate | Evidence goes to |
|---|---|---|
| 1 | Orientation, this plan | this file |
| 2a | Independent review of the rate theorem of #25: ACCEPT or REJECT | `EVIDENCE.md`, `reviews/REVIEW_RATE.md` |
| 2b | Independent review of the seam-onset certificate and of the all-`k` proof note | `EVIDENCE.md`, `reviews/REVIEW_SEAM.md` |
| 2c | If 2a accepts: theorem with proof in the SIDMA draft, regression tests, `MATH_DIFF.md`, rebuilt PDF. If 2b accepts: at most a short statement in the JOGO draft | manuscript diffs, tests |
| 3a | Full test suites and every verifier on both heads | `EVIDENCE.md` |
| 3b | From-scratch recheck of the upper witnesses `n >= 8`, the square-radius results, the upper bounds of Paper II | `reviews/RECHECK_P1.md`, `reviews/RECHECK_P2.md` |
| 3c | Every bibliography entry against its source; every URL, SHA and tag | `reviews/P1_BIBCHECK.md`, `reviews/P2_BIBCHECK.md` |
| 4 | Editor-facing pass, one agent per paper, against the journal's current scope, instructions and AI policy | `reviews/EDITOR_P1.md`, `reviews/EDITOR_P2.md`, `VOICE_NOTES.md` |
| 5 | Integration branch merges both lines and accepted #25 material; hosted CI green; merge commit into `main`; annotated tags; links set to tags; every cited SHA reachable from `main`; superseded PRs closed | `EVIDENCE.md` |
| 6 | `submission/arxiv_p2_v4`, `arxiv_p1_v5`, `p1_jogo`, `p2_sidma`, each with `SUBMIT_HERE.md`; `submission/AUTHOR_ACTIONS_IT.md` | `submission/` |
| 7 | Fresh agent rebuilds from the tags, compares PDFs by extracted text, checks links and journal instructions | `reviews/FINAL_CHECK.md` |

## Decisions

- **Work on the two line branches, then integrate.** Manuscript and
  verification work happens on `fable/final-p1` and `fable/final-p2`, so
  that each paper keeps a linear history on its own line and two agents can
  work in parallel. `integration/final-delivery` merges both with merge
  commits. This dossier lives on the integration branch from the start.
- **Tag placement.** A manuscript cannot contain the SHA of the commit that
  contains it. Manuscripts therefore cite tag names, and the tags point at
  commits on `main` after the merge. `\GeneralRadiiCommit` is set to the
  SHA of the commit that holds the cited artifacts, which is an ancestor of
  the tag.
- **arXiv TeX check.** arXiv compiles with TeX Live 2025; the local TeX is
  TeX Live 2025. The tarballs are compiled in an empty directory with only
  their own contents. That is the test available here; it is not arXiv's
  own build.
- **Independence.** Reviewers are fresh agents given the statement, the
  manuscript and the repository. They write their own checking code and do
  not read the existing verifiers before recording a verdict.

## Stop conditions

A mathematical error affecting a claim of the public arXiv versions; hosted
CI that cannot pass without weakening a test or a verifier; a step that
needs the author's accounts, signature or a third party.
