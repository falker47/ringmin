# Final delivery: log

Append-only. Times are UTC.

- 2026-12-01T10:55Z. Start. Working tree clean on `fable/research-sprint`
  @ `ea59847`. Read AGENTS.md and the task prompt.
- 2026-12-01T10:58Z. `gh pr list --state all`: 29 PRs. Chain of bases and
  heads recorded in [PLAN.md](PLAN.md). `gh pr checks` on #21, #22, #25: all
  pass.
- 2026-12-01T11:00Z. The clone was shallow (`git rev-parse
  --is-shallow-repository` = true), which hid the merge base of the Paper II
  line. `git fetch --unshallow`. Merge bases: Paper I line `c26400b`
  (= `main`), Paper II line `75a2f44`.
- 2026-12-01T11:05Z. Created `integration/final-delivery` from `main`,
  `fable/final-p1` from `9c973a8`, `fable/final-p2` from `b999f9f`
  (worktrees outside the repository folder). Nothing pushed yet.
- 2026-12-01T11:08Z. Started four independent agents: review of the rate
  theorem (#25), review of the seam certificate and the all-`k` note,
  bibliography and link check of Paper I, the same for Paper II.
- 2026-12-01T11:12Z. Started the test suites and every verifier on both
  heads in the background (`PYTHONPATH=src`, runtime `python.exe`).
- 2026-12-01T11:16Z. Started two more independent agents: from-scratch
  recheck of the Paper I upper witnesses `n = 8..14` and Table 5 (square
  radii); from-scratch recheck of the Paper II upper bounds, the
  square-radius lower bound (SM13) and the worked LP example.
- 2026-12-01T11:20Z. Wrote PLAN.md, this log and HANDOFF.md.
