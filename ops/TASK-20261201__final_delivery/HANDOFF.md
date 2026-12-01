# Final delivery: handoff

Updated 2026-12-01T12:12Z. A new session continues from this file alone.

## Exact state

| Item | State |
|---|---|
| `main` | `c26400b`, unchanged |
| `integration/final-delivery` | from `main`; holds only this dossier |
| `fable/final-p1` | local only, = `review/p1-square-radii` @ `9c973a8` |
| `fable/final-p2` | local only, = `review/p2-square-radius-project` @ `b999f9f` |
| PRs | none merged, none closed, none opened in this run |
| Tags | none created |
| Manuscripts | untouched |

Gates (see [PLAN.md](PLAN.md)): 1 and 3a done, evidence in
[EVIDENCE.md](EVIDENCE.md). 2a, 2b, 3b, 3c running (agents resumed after a
usage-limit stop), no verdict recorded yet. 4 started (report-only agents,
paused). 2c, 5, 6, 7 not started. A trial merge of both lines into `main`
had no conflict and passed every suite; it was not pushed.

Reports of the agents are written outside the repository, in the session's
scratch folder, and are copied into `reviews/` of this dossier when each
gate closes. If the session ended before that, those reports are lost and
the gate must be run again.

## Resume prompt

```text
Continue the Ringmin final delivery (repository falker47/ringmin). Read
ops/TASK-20261201__final_delivery/HANDOFF.md, PLAN.md and TASK_LOG.md on
branch integration/final-delivery and continue from the first gate that
HANDOFF.md does not mark as done, in the order of PLAN.md. Fetch with
explicit refspecs (the default refspec covers only main):
git fetch origin '+refs/heads/*:refs/remotes/origin/*'. Keep the
authorizations and prohibitions of PLAN.md. Run tests with PYTHONPATH=src
and the runtime's own python.exe. Gates with no evidence file in the
dossier have to be run again. Keep TASK_LOG.md and HANDOFF.md current,
commit and push after each gate.
```
