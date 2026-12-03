# Form A draft: TraceVerity

*Draft. Use only if the committee or guide asks for the full form. Copy onto the official SRMIST Form A after checking every field.*

| Field | Proposed entry |
|---|---|
| 1. Title of the project | Semantic differential testing of Linux security telemetry for forensic evidence reliability (TraceVerity) |
| 2. Investigator (name, department, course) | [Keshav: full name, department, programme and year, register number] |
| 3. Guide / co-guide / co-investigators | [Keshav: guide's name and designation] |
| 4. Date of approval by SRM Scientific Committee | [Keshav: if required for a non-human-participant project; ask guide] |
| 5. Sources of funding | [Keshav: none / department / other]. No commercial sponsor; no conflict of interest [confirm]. |
| 6. Primary and secondary objectives | Primary: find, systematically and with an independent outcome oracle, cases where Linux security telemetry (Linux Audit, eBPF-based monitors) records two executions with different outcomes identically (blind spots). Secondary: minimise each counterexample and measure how often blind spots occur under event loss. |
| 7. Background and justification | See the project's NOVELTY.md and paper draft; [Keshav: paste a 5–8 line summary]. |
| 8. Study hypothesis / research question | As pre-registered in docs/paper/EXPERIMENT_PLAN.md [Keshav: paste once written]. |
| 9a. Study design | Laboratory experiments in virtual machines owned by the investigator. Test programs are generated and run automatically inside the VMs; the monitors under test record them. |
| 9b. Sample size with justification | Not applicable to people. Experimental runs: at least 3 independent runs per configuration, sized in EXPERIMENT_PLAN.md for 95% confidence intervals. |
| 9c–9l. Groups, inclusion/exclusion, intervention, control, drugs, randomisation, concealment, blinding | Not applicable: no human participants. |
| 9i. Investigations / procedures | Automated laboratory experiments only; see 9a. |
| 9m. Brief procedure | Laboratory experiments in virtual machines owned by the investigator. Test programs are generated and run automatically inside the VMs; the monitors under test record them. |
| 10. Setting of recruitment | Not applicable: no participants are recruited. |
| 11. Period of recruitment | Not applicable. |
| 12. Potential risks | No risk to people. Dual-use risk: a blind spot is a way to evade monitoring. Controlled by running probe programs only in isolated VMs, not releasing them as ready-made attack tools, and coordinated disclosure to monitor maintainers (Linux Audit, Falco, Tetragon and others) with a 90-day default embargo before publication. |
| 13. Expected benefits to the participant | Not applicable (no participants). Benefit to the field: see objectives. |
| 14. Exemption from informed consent? | Yes, because there are no human participants: None. No person other than the investigator takes part, and no personal data is collected or processed. |
| 15. Consent forms Part 1 and 2 | Not applicable. |
| 16. Children's assent | Not applicable. |
| 17. Case report (data collection) form | Not applicable. Data are machine-generated: Only telemetry produced by the investigator's own test programs inside the investigator's VMs. No real users and no third-party systems. |
