# AUTOPILOT — TraceVerity
## Queue
Target venue: IEEE Transactions on Information Forensics and Security (TIFS, Q1, rolling; IEEEtran journal, 10-pt double column; ≤13 pages first submission / ≤16 revised, all references included; abstract 150–250 words; single-anonymized review, no anonymisation; EDICS required) – rules in docs/paper/IEEE_AUTHOR_GUIDELINES.md (read 4 Dec 2026); alternative IEEE TDSC. Length: full ≤11 pages + condensed 7–8-page version (PAPER_LENGTH_PLAN.md).
Readiness: draft
- [x] 1. Core: raw Linux Audit parser (event grouping, hex decoding, bad-line reporting, serial gaps), event-loss gate, paired differential check with verdicts distinguished / blind / inconclusive / not_applicable, tests, CI
- [ ] 2. Counterexample minimiser: delta-debugging (ddmin) over the paired programs' action lists so a BLIND pair shrinks to the smallest pair that is still blind; tests on synthetic action lists
- [ ] 3. Paired-execution generator spec + generator for file-system actions (open/write/rename/unlink/chmod) where both runs act but outcomes differ; property tests
- [ ] 4. Independent outcome oracle: snapshot/hash of the affected objects taken outside the audited process tree; tests that oracle and telemetry are computed independently
- [ ] 5. Audit collector harness script: auditctl rules per experiment, record `auditctl -s` lost counter before/after, `ausearch --raw` export; dry-run tests
- [ ] 6. eBPF collector (bpftrace or libbpf) with the same event schema as Audit; normalisation tests
- [ ] 7. Experiment plan E1–E15 written out; fix E4 and E15 so they match the oracle design
- [ ] 8. Formal section: diagnosability as a 2-safety hyperproperty; definitions match the code's verdicts
- [ ] 9. Position against ProvMark (Middleware 2019), Michael et al. (ACSAC 2020), Mohammed et al. 2026 and Houssel et al. 2026 after reading them in full
- [ ] 10. BLOCKED: needs Keshav – a Linux VM (local, no paid cloud) with auditd and eBPF to run real captures — VM harness and all real experiments
- [ ] 11. Novelty (docs/NOVELTY.md): validity experiment – the method must automatically rediscover a known hand-found blind spot (Phantom-style TOCTOU race or missing write payload) before any new-blind-spot claim.
- [ ] 12. Novelty: read ProvMark, Michael et al. 2020, Mohammed et al. 2026, Houssel et al. 2026 and the Phantom attack material in full; refresh the prior-art search; apply the kill criterion.
## Run log
- 2026-12-04 (IST) · research · Created Python package `traceverity`: Linux Audit raw-log parser, event-loss gate (kernel lost counter + serial gaps + unparsed lines), paired differential check (2-safety question) with volatile-field projection; synthetic auditd-format fixtures (labelled synthetic); 18 tests; CI on Python 3.10/3.12/3.13; queue, submission checklist · ce9f2f3 · tests: pass · skills: engineering:testing-strategy · next: 2. counterexample minimiser · blockers: target venue, VM for real captures
