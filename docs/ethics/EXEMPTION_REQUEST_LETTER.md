# Request for confirmation that ethics committee review is not required

To: The Member Secretary, Ethics (Human) Committee, Dept of Pharmacology, SRM MCH&RC [Keshav: or the committee your guide names]

From: [Keshav: full name, programme, department, register number], SRM Institute of Science and Technology

Guide: [Keshav: guide's name and designation]

Date: [Keshav]

**Subject: Request for confirmation that the research project "Semantic differential testing of Linux security telemetry for forensic evidence reliability (TraceVerity)" does not require full ethics committee review**

Respected Sir/Madam,

I am carrying out the above research project under the guidance of [Keshav: guide's name], and I intend to submit the results to IEEE Transactions on Information Forensics and Security. I request the Committee's confirmation that the project does not require full review, for the reasons below.

1. **Objective.** Primary: find, systematically and with an independent outcome oracle, cases where Linux security telemetry (Linux Audit, eBPF-based monitors) records two executions with different outcomes identically (blind spots). Secondary: minimise each counterexample and measure how often blind spots occur under event loss.
2. **Design.** Laboratory experiments in virtual machines owned by the investigator. Test programs are generated and run automatically inside the VMs; the monitors under test record them.
3. **Data.** Only telemetry produced by the investigator's own test programs inside the investigator's VMs. No real users and no third-party systems.
4. **Human participants.** None. No person other than the investigator takes part, and no personal data is collected or processed.
5. **Risks and how they are controlled.** No risk to people. Dual-use risk: a blind spot is a way to evade monitoring. Controlled by running probe programs only in isolated VMs, not releasing them as ready-made attack tools, and coordinated disclosure to monitor maintainers (Linux Audit, Falco, Tetragon and others) with a 90-day default embargo before publication.
6. **Data protection and law.** No personal data of other people is processed. Experiments are confined to systems I own or am authorised in writing to use, in line with the Information Technology Act, 2000 (s. 43). The project notes on the Digital Personal Data Protection Act, 2023 are kept in the project's LEGAL_NOTES.md.
7. **Commitment.** If the design changes to involve human participants or their personal data, I will submit a full application on Form A and wait for approval before starting that part.

I would be grateful for a written confirmation, which I will cite in the paper's ethics statement.

Yours faithfully,

[Keshav: signature] [Keshav: name]

Forwarded by the guide: [signature] [name, designation]

Enclosures: one-page project summary [Keshav: optional]; Form A (if required).
