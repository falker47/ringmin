# Final delivery: evidence

One section per gate of [PLAN.md](PLAN.md). Commands were run in this task
unless a line says otherwise. Local environment: Windows 11, Python 3.14.3
(`pythoncore-3.14-64\python.exe`), python-flint 0.9.0, numpy 2.4.3, scipy
1.17.1, mpmath 1.3.0, pytest 9.0.2, TinyTeX (TeX Live 2025). Every command
ran with `PYTHONPATH=src` from the root of the checkout under test, because
the `ringmin` package installed in this Python points at another directory.

## Gate 3a: test suites and verifiers on the two heads

Heads: Paper I `review/p1-square-radii` @ `9c973a8`, Paper II
`review/p2-square-radius-project` @ `b999f9f`. Run 2026-12-01, 11:18–11:22 UTC.

| Command | Paper I head | Paper II head | Checks | Coupled to production code |
|---|---|---|---|---|
| `python -m pytest` | exit 0, `101 passed` | exit 0, `110 passed, 1 skipped, 4 subtests passed` | unit and regression tests | yes |
| `python verify.py --start 3 --stop 8 --skip-frontier` | exit 0, all PASS | exit 0, all PASS | incumbents and local optimality; a smoke check | no |
| `python scripts/frontier_logs.py restore` then `python verify.py --start 3 --stop 14` | exit 0, `frontier=PASS` for `n = 3..14` | exit 0, same | historical frontier evidence, 12 restored logs | no |
| `python -I -S verify_global_brackets.py` | exit 0 | exit 0 | linear brackets `n = 3..14`, both endpoints | no |
| `python -I -B independent_check/fable_proofcheck` | exit 0, `46 items, 0 failures` | exit 0, `28 items, 0 failures` | proof-check items of November 2026 | no |
| `python -I -S paper_assets/paper_ii_journal/verify_package.py` | n/a | exit 0, 38 + 26 payload hashes | package integrity | no |
| `python -I paper_assets/paper_ii_journal/verify_math.py --with-lp` | n/a | exit 0 | bounded LP certificates, S1 controls | no |
| `python -I -B independent_check/p2` | n/a | exit 0, `130 passed, 0 failed` | referee clean-room checks (#15) | no |
| `python -I -B -m unittest discover -s independent_check/p2` | n/a | exit 0, 4 tests | same | no |
| `python -I -B -m unittest discover -s independent_check/p2_lp_example` | n/a | exit 0, 6 tests | worked LP example (#17) | no |
| `python -I -S -B independent_check/p2_squared/check.py` | n/a | exit 0, `PASS offline arithmetic and finite checks` | square-radius bounds (#16), 5,118,400 pairs | no |

Without the restore step, `verify.py --start 3 --stop 14` exits 1 with
`progress log missing` for every `n`. The progress logs are not tracked;
README.md documents the restore step. This is the documented behaviour of a
fresh clone, not a failure of the certificates.

Both worktrees were clean (`git status --short` empty) after the runs.

Not checked by this gate: that the witnesses and bounds are right
independently of the repository's own checkers (gate 3b); hosted CI on the
integrated tree (gate 5); other builds of the Windows Python alias. Only
the one Python build installed on this machine was available, so that item
of CURRENT_STATUS.md stays unverified. Hosted CI runs on Linux.

## Trial merge (preparation for gate 5)

In a throwaway checkout, `origin/main` merged with `--no-ff` first with the
Paper II head and then with the Paper I head. Both merges were automatic,
with no conflict. On the merged tree `python -m pytest` gave
`152 passed, 1 skipped, 4 subtests passed`, and the verifiers of the table
above exited 0. The trial commits were never pushed.
