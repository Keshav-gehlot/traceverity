# Experiment plan (pre-registration) — TraceVerity

**Status: DRAFT, NOT YET PRE-REGISTERED.** Written 3 Dec 2026 from the paper's own evaluation section by the drafting session (Claude). It becomes a pre-registration only when Keshav freezes it: record the date and the commit hash under "Freeze" below, before any test data, real backup, real capture or cloud measurement is analysed. After the freeze, every change goes into the deviations log with date and reason; nothing is edited silently. Fields marked [Keshav: …] are decisions for the author.

## Freeze
- Frozen on: [Keshav: date] · commit: [Keshav: hash] · ethics/legal prerequisites met: [Keshav: record reference]

## Questions and hypotheses
- H0 (validity gate, must pass first): from generated pairs alone, TraceVerity rediscovers at least one known hand-found blind spot (a Phantom-style argument race or a missing write payload) within [Keshav: budget, e.g. 10,000 pairs]. If it fails, no new blind spot is claimed and the failure is reported.
- H1: under default Linux Audit rules, the blind-pair rate for the file-system action family is greater than zero at the record-content strength. Primary outcome: blind pairs per thousand complete captures.
- H2: hardened Audit rules give a lower blind-pair rate than default rules for the same action families.
- H3: Audit and eBPF monitors differ in which action families are blind (the catalogue is not identical).

## Design
- Experiments E1–E15 as listed in the paper; E4 and E15 must be rewritten to match the oracle design (outcomes hashed from outside the audited process tree) before the freeze.
- Each run in a fresh virtual-machine snapshot; at least two kernel versions [Keshav: which].
- Only captures with loss verdict "complete" are judged; lossy and unknown captures are counted and reported.
- Unit of analysis: one independent campaign (fresh generator seed, fresh snapshots). At least 3 campaigns per configuration.

## Analysis
- Blind-pair rate with Wilson 95 % intervals per campaign and pooled by bootstrap over campaigns; if zero blind pairs are seen, report the one-sided 95 % upper bound (about 3/n, the rule of three).
- Inconclusive fraction, 1-minimal reproducer size, time to first blind pair, each with 95 % intervals.

## Prerequisites
- Coordinated disclosure to the Linux Audit and eBPF tool maintainers before publishing any new blind spot; dates recorded (ETHICS_AND_INTEGRITY.md).

## Rules common to every analysis
- At least 3 independent runs per cell; 95 % intervals; effect sizes with their intervals; all runs reported, including failed and inconclusive ones.
- No benchmarking crimes (van der Kouwe et al., EuroS&P 2019): same inputs, same hardware class and versions for every system compared; versions and configurations recorded.
- Multiple comparisons: Holm correction across the primary hypotheses of this plan.
- Negative and null results are reported in the paper.

## Deviations log
| Date | Change | Reason | Effect on results |
|---|---|---|---|
