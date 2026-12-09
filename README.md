# TraceVerity

Research project. See [docs/PROJECT_BRIEF.md](docs/PROJECT_BRIEF.md) for the plan, dates and status.

## Code (`src/traceverity`)
- `audit.py`: raw Linux Audit log parser (event grouping, hex decoding, bad lines, serial gaps)
- `gate.py`: event-loss gate. A capture with lost events, serial gaps or unparsed lines is refused.
- `differential.py`: paired differential check. Verdicts are distinguished, blind, inconclusive or not_applicable.
- `minimise.py`: counterexample minimiser (ddmin, Zeller and Hildebrandt 2002). It shrinks a BLIND paired program to a 1-minimal list of steps. Only BLIND counts as still failing, so a reduction whose capture failed the loss gate is never accepted.

Run the tests with `pip install -e .[dev] && pytest`. They use synthetic inputs only; no real captures have been made yet (task 10).
