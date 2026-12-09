# TraceVerity – novelty position (4 Dec 2026)

Status: **candidate claim, not a proven novelty.** A search can show that something *was* done; it can never show that nothing was. This claim has to survive full-text reading of the closest work and an adversarial internal review before it goes into the paper. Written 4 Dec 2026 after targeted searches (OpenAlex title search + web); not a systematic review.

## Not novel (cite, don't claim)
- **Evaluating telemetry for forensics:** Michael et al. (ACSAC 2020); Mohammed et al. (2026 preprint, includes eBPF).
- **Benchmarking provenance recorders:** ProvMark (Middleware 2019) compares recorder graphs for one target program against a background program.
- **Individual telemetry blind spots found by hand:** e.g. the "Phantom attack" (Guo & Zeng, DEF CON 29, 2021), a time-of-check/time-of-use race in syscall tracing that makes Falco/eBPF/auditd record arguments the kernel did not use.

## Candidate novelty: a method that *finds* telemetry blind spots automatically, judged by real outcomes
**Claim.** The blind spots known so far (Phantom-style races, missing data payloads, aliasing paths) were each found by hand. TraceVerity is a **systematic, oracle-checked method** that:
1. generates pairs of executions that both act but reach **different real outcomes**, judged by an oracle independent of the telemetry;
2. asks whether the projected telemetry can tell them apart (a 2-safety / diagnosability question);
3. **refuses to judge lossy captures** (event-loss gate);
4. **shrinks** every blind pair to a minimal, reproducible counterexample.

The output is a catalogue of blind spots with minimal reproducers, for Linux Audit and eBPF side by side.

**Why this is more than integration:**
- ProvMark compares recorders' outputs for the *same* behaviour, with no outcome oracle.
- Michael et al. and Mohammed et al. measure sufficiency for known attack scenarios.
- None of them *searches* for pairs where different outcomes look identical.

**Strongest evidence the method would give:** automatic rediscovery of a known hand-found blind spot (e.g. a Phantom-style race or a missing write payload), plus at least one previously unreported one. Only real VM captures can show this.

## Must address before claiming
- Read ProvMark, Michael et al. 2020, Mohammed et al. 2026, Houssel et al. 2026 and the Phantom attack material in full.
- Experiment: rediscover a known blind spot automatically, as a validity check for the method.

## Searches (4 Dec 2026)
- **OpenAlex:**
  - differential testing audit logging provenance fidelity
  - eBPF security monitoring evasion blind spots syscall tracing
- **Web:** eBPF/auditd TOCTOU evasion, Phantom attack.

## Searches (10 Dec 2026)
- **OpenAlex:**
  - delta debugging minimization audit log telemetry counterexample (no relevant hit)
  - differential testing system auditing provenance completeness
- **Hit to read:** Chen, Wu, Haeberlen, Zhou and Loo, "The Good, the Bad, and the Differences: Better Network Diagnostics with Differential Provenance", ACM SIGCOMM 2016, doi:10.1145/2934872.2934910. It also reasons about pairs: it compares the provenance of a good and a bad event to diagnose network faults. It assumes the provenance is complete and doesn't test whether telemetry is faithful. Seen in OpenAlex search results only (title and metadata, not the paper itself). Pre-2021, so cite it only as named closest prior art. Read it in full under task 12.
- Not reached: IEEE Xplore, Google Scholar and ACM DL (not searched this run). No result met the kill criterion. The claim is unchanged and remains a candidate claim.

## Kill criterion
If a paper already generates outcome-differing execution pairs to test telemetry (any recorder), TraceVerity must narrow to the eBPF vs Audit comparison, the loss gate and the minimiser.
