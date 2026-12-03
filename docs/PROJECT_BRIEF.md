# TraceVerity — project brief

Title: **"Semantic Differential Testing of Linux Security Telemetry for Forensic Evidence Reliability"**.

## In one line
Test whether Linux security telemetry (Linux Audit, eBPF) records what actually happened, by running paired executions that act but reach different outcomes and checking whether the telemetry can tell them apart.

## Constraints
- Sole author.
- No ML/AI detection.
- Open source.
- Linux VM + C/Python + Linux Audit + eBPF.
- No paid cloud.

## What to build
- VM harness.
- An independent outcome oracle.
- Audit and eBPF collectors.
- Event-loss gating.
- A paired-execution generator (both executions act but reach different outcomes).
- A counterexample minimiser.
- Experiments **E1–E15**. Fix **E4 and E15** so they match the oracle design.

## Theory and prior art
- 2-safety hyperproperties and diagnosability.
- Closest prior art: **ProvMark** (Middleware 2019).

## Dates
- **Stop/go gate: 21 Feb 2027.**
- **Deadline: 15 Apr 2027.**

## Status (4 Dec 2026)
- Python package `traceverity`: Linux Audit parser, event-loss gate and paired differential check, 18 tests on synthetic auditd-format fixtures, CI. Queue in AUTOPILOT.md; checklist in docs/paper/SUBMISSION_CHECKLIST.md. No real captures yet (needs a Linux VM).
- Target publication venue not chosen yet: the agent will propose a Q1/Q2 venue and ask Keshav to confirm.

## Publication standard
Written to the standard of a Q1/Q2 venue reviewer. Acceptance can never be guaranteed; the aim is that nothing a careful reviewer could reject it for is left unfixed.
- Keep a submission checklist for the target venue: template and page limit; anonymisation if double-blind; novelty against the closest prior work; complete related work; threat model and assumptions; reproducible methodology; baselines; statistics (95% CIs, effect sizes, repeated runs); threats to validity and limitations; ethics and legal statement; data and code availability; publication-quality figures; verified references.
- Never invent or embellish results, numbers, citations or novelty. Unmeasured results stay as marked placeholders; unverified citations become [CITATION NEEDED].
- A paper is not "submission-ready" while any placeholder, unverified citation, unrun experiment or synthetic-only result presented as final remains.
- Never commit secrets, credentials or raw/private datasets.

## Source of this brief
Compiled on 2 Dec 2026 (IST) from the project briefs Keshav gave the nightly build agents and from the repository state checked that night. Update this file when the plan changes.

## References, base paper and gap
See [REFERENCES.md](REFERENCES.md): checked references, the base paper(s), and the research gap this work targets.
