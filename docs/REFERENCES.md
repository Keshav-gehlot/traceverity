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

That is TraceVerity's gap. Note that evaluating telemetry *for forensics* is not new in itself: Michael et al. (ACSAC 2020) test whether approximated audit logs stay forensically valid, and Mohammed et al. (2026 preprint) measure forensic sufficiency of telemetry including eBPF. TraceVerity's claim must rest on the paired-outcome / 2-safety method, not on 'first forensic evaluation of telemetry'. Houssel et al. (2026, arXiv) study kernel telemetry options for security provenance and must be read and positioned against before submission.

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

### Found on Google Scholar and ACM DL (2 Dec 2026)
- **[michael2020]** Noor Michael et al. "On the Forensic Validity of Approximated Audit Logs". *ACSAC*, 2020. https://doi.org/10.1145/3427228.3427272
- **[inam2022config]** Muhammad Adil Inam et al. "Forensic Analysis of Configuration-based Attacks". *NDSS*, 2022. https://doi.org/10.14722/ndss.2022.23057
- **[inam2023sok]** Muhammad Adil Inam et al. "SoK: History is a Vast Early Warning System: Auditing the Provenance of System Intrusions". *IEEE Symposium on Security and Privacy*, 2023. https://doi.org/10.1109/SP46215.2023.10179405
- **[zipperle2022]** Michael Zipperle and others. "Provenance-based Intrusion Detection Systems: A Survey". *ACM Computing Surveys*, 2022. https://doi.org/10.1145/3539605
- **[mohammed2026k8s]** Isah Mohammed et al. "Forensic Sufficiency in Ephemeral Kubernetes: A Controlled Multi-Layer Telemetry Study Under Workload Scaling and Active Tampering". *SSRN (not peer reviewed)*, 2026. https://doi.org/10.2139/ssrn.7389756

## IEEE Xplore search (2 Dec 2026)
IEEE Xplore was searched through a web search restricted to ieeexplore.ieee.org (the site and its API are not reachable directly from the build environment); every hit kept above was then confirmed in OpenAlex by its DOI.
- Query: "Linux audit eBPF provenance telemetry completeness system auditing"
- Query: "provenance graph system audit log fidelity evaluation host intrusion detection"
- Finding: IEEE Xplore results are provenance-based intrusion detectors that consume audit telemetry and assume it is faithful; none tested that assumption. They support TraceVerity's motivation rather than compete with it.

## Google Scholar and ACM Digital Library search (2 Dec 2026)
Google Scholar result pages were read through a web scraper; ACM DL was searched with a web search restricted to dl.acm.org. Every paper kept was confirmed in OpenAlex (title, first author, year) and its DOI recorded.
- Query: [Google Scholar, since 2019] "Linux audit" OR eBPF telemetry provenance completeness evaluation forensic
- Query: [ACM DL] provenance audit Linux telemetry completeness eBPF auditd evaluation (no results)
- Finding: Important close work: Michael et al. (ACSAC 2020) ask whether *reduced/approximated* audit logs still answer forensic questions correctly, and Mohammed et al. (2026 preprint) measure forensic sufficiency of telemetry sources including eBPF under tampering. Both evaluate telemetry for forensics, so TraceVerity cannot claim to be the first to do so. What remains distinctive: the 2-safety / paired-outcome framing with an independent outcome oracle, event-loss gating and minimised counterexamples. ALASTOR (Datta et al., USENIX Security 2022) also came up but is not indexed in OpenAlex — check it by hand.

## 2021+ reference rule (9 Dec 2026)
Keshav's rule: cite work from 2021 or later; an older entry stays only as the original source of an algorithm, technology or standard, or as named closest prior art. Superseded entries are commented in `docs/references.bib` and no longer cited; nothing was deleted.
- Replaced: ma2016protracer → zeng2022shadewatcher (SHADEWATCHER, IEEE S&P 2022); hassan2018 → cheng2024kairos (Kairos, IEEE S&P 2024); milajerdi2019holmes → wang2022threatrace (THREATRACE, IEEE TIFS 2022). Metadata (authors, title, venue, year, DOI) checked against OpenAlex on 9 Dec 2026; the papers themselves were not read in full.
- Kept as originals (13): sampath1995 and mckeeman1998 (differential testing), zeller2002 (delta debugging), barthe2004 and terauchi2005 (self-composition), clarkson2010 (hyperproperties), king2003backtracking, pohly2012hifi, gehani2012spade, bates2015lpm, pasquier2017camflow (provenance systems), chan2019provmark and michael2020 (closest prior art on provenance/audit evaluation).
- Printed bibliography after the change: 23 entries, 10 from 2021+, 13 kept originals.

## Still to do before submission
- [ ] Read Houssel et al. 2026 in full and state precisely how TraceVerity differs.
- [ ] Search for *differential testing of audit/telemetry*, *eBPF security monitoring evasion* and *syscall tracing completeness* (USENIX Security, CCS, NDSS, S&P, RAID, DIMVA, FSI:DI, 2019–2026).

BibTeX for every paper above: `docs/references.bib`.
