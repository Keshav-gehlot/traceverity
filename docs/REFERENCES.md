# TraceVerity — references, base papers and research gap

## How these references were checked
Every paper below was looked up on 2 Dec 2026 in OpenAlex (by DOI or title) or arXiv, and its title, first author and year matched; DOIs were corrected where the lookup showed a different one. Standards and web pages are listed separately and were not checked that way. This list comes from targeted searches, **not a systematic literature review**: the gap statement is a working position to be confirmed, not a novelty claim. Never cite a paper in the manuscript without reading it.

## Base paper(s)
- **[chan2019provmark]** Sheung Chi Chan et al. "ProvMark: A Provenance Expressiveness Benchmarking System". *ACM/IFIP Middleware*, 2019. https://doi.org/10.1145/3361525.3361552
  - *Why it is the base:* ProvMark benchmarks the *expressiveness* of provenance recorders (SPADE, OPUS, CamFlow) by recording a target and a near-identical background program and comparing the graphs. TraceVerity is the closest successor: it asks whether telemetry can *distinguish executions that reach different outcomes*, judged by an independent outcome oracle.

## The gap we are trying to fill
Provenance and audit systems (Hi-Fi, LPM, SPADE, CamFlow) are judged by what they capture, and ProvMark compares recorders by the graph a small program produces. Investigation systems (ProTracer, HOLMES) *assume* the telemetry is faithful. In the literature checked for this file we did not find work that:
1. treats forensic reliability of Linux telemetry (Linux Audit, eBPF) as a **2-safety hyperproperty / diagnosability** question: *can an investigator tell two executions apart when their real outcomes differ?*;
2. generates **paired executions that both act but reach different outcomes**, checks them against an **independent outcome oracle**, and **gates on event loss** so missing events are not mistaken for indistinguishability;
3. **minimises counterexamples** (delta-debugging style) into small, reproducible reports.

That is TraceVerity's gap. Houssel et al. (2026, arXiv) study kernel telemetry options for security provenance and must be read and positioned against before submission.

## Related work by theme

### Provenance capture and benchmarking
- **[king2003backtracking]** Samuel T. King and Peter M. Chen. "Backtracking intrusions". *ACM SOSP*, 2003. https://doi.org/10.1145/945445.945467
- **[pohly2012hifi]** Devin J. Pohly et al. "Hi-Fi: Collecting high-fidelity whole-system provenance". *ACSAC*, 2012. https://doi.org/10.1145/2420950.2420989
- **[gehani2012spade]** Ashish Gehani and Dawood Tariq. "SPADE: Support for Provenance Auditing in Distributed Environments". *ACM/IFIP/USENIX Middleware*, 2012. https://doi.org/10.1007/978-3-642-35170-9_6
- **[bates2015lpm]** Adam Bates et al. "Trustworthy Whole-System Provenance for the Linux Kernel". *USENIX Security Symposium*, 2015.
- **[pasquier2017camflow]** Thomas Pasquier et al. "Practical whole-system provenance capture". *ACM SoCC*, 2017. https://doi.org/10.1145/3127479.3129249
- **[chan2019provmark]** Sheung Chi Chan et al. "ProvMark: A Provenance Expressiveness Benchmarking System". *ACM/IFIP Middleware*, 2019. https://doi.org/10.1145/3361525.3361552

### Audit-log based attack investigation (users of the telemetry)
- **[ma2016protracer]** Shiqing Ma et al. "ProTracer: Towards Practical Provenance Tracing by Alternating Between Logging and Tainting". *NDSS*, 2016. https://doi.org/10.14722/ndss.2016.23350
- **[hassan2018]** Wajih Ul Hassan et al. "Towards Scalable Cluster Auditing through Grammatical Inference over Provenance Graphs". *NDSS*, 2018. https://doi.org/10.14722/ndss.2018.23141
- **[milajerdi2019holmes]** Sadegh M. Milajerdi et al. "HOLMES: Real-Time APT Detection through Correlation of Suspicious Information Flows". *IEEE Symposium on Security and Privacy*, 2019. https://doi.org/10.1109/SP.2019.00026

### Theory: hyperproperties, 2-safety, diagnosability
- **[clarkson2010]** Michael R. Clarkson and Fred B. Schneider. "Hyperproperties". *Journal of Computer Security*, 2010. https://doi.org/10.3233/JCS-2009-0393
- **[terauchi2005]** Tachio Terauchi and Alex Aiken. "Secure Information Flow as a Safety Problem". *Static Analysis Symposium (SAS)*, 2005. https://doi.org/10.1007/11547662_24
- **[barthe2004]** Gilles Barthe et al. "Secure information flow by self-composition". *IEEE Computer Security Foundations Workshop*, 2004. https://doi.org/10.1109/CSFW.2004.1310735
- **[sampath1995]** Meera Sampath et al. "Diagnosability of discrete-event systems". *IEEE Transactions on Automatic Control*, 1995. https://doi.org/10.1109/9.412626

### Method: differential testing and minimisation
- **[mckeeman1998]** William M. McKeeman. "Differential Testing for Software". *Digital Technical Journal*, 1998.
- **[zeller2002]** Andreas Zeller and Ralf Hildebrandt. "Simplifying and isolating failure-inducing input". *IEEE Transactions on Software Engineering*, 2002. https://doi.org/10.1109/32.988498

### Recent close work to read before claiming novelty
- **[houssel2026]** Paul R. B. Houssel et al. "A Study of Kernel Telemetry Options for Security-Oriented Provenance". *arXiv*, 2026. https://doi.org/10.48550/arxiv.2608.11418

### Found on IEEE Xplore (2 Dec 2026)
- **[bilot2023]** Tristan Bilot et al. "Graph Neural Networks for Intrusion Detection: A Survey". *IEEE Access*, 2023. https://doi.org/10.1109/ACCESS.2023.3275789
- **[yu2025pgaid]** Ziyang Yu et al. "PGAid: An Interpreter for Provenance-Based Intrusion Detection Based on DeepAid". *IEEE CSCWD*, 2025. https://doi.org/10.1109/CSCWD64889.2025.11033537

## IEEE Xplore search (2 Dec 2026)
IEEE Xplore was searched through a web search restricted to ieeexplore.ieee.org (the site and its API are not reachable directly from the build environment); every hit kept above was then confirmed in OpenAlex by its DOI.
- Query: "Linux audit eBPF provenance telemetry completeness system auditing"
- Query: "provenance graph system audit log fidelity evaluation host intrusion detection"
- Finding: IEEE Xplore results are provenance-based intrusion detectors that consume audit telemetry and assume it is faithful; none tested that assumption. They support TraceVerity's motivation rather than compete with it.

## Still to do before submission
- [ ] Read Houssel et al. 2026 in full and state precisely how TraceVerity differs.
- [ ] Search for *differential testing of audit/telemetry*, *eBPF security monitoring evasion* and *syscall tracing completeness* (USENIX Security, CCS, NDSS, S&P, RAID, DIMVA, FSI:DI, 2019–2026).

BibTeX for every paper above: `docs/references.bib`.
