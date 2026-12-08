# Submission checklist – TraceVerity

Venue: IEEE TIFS (alternative IEEE TDSC); Keshav decided 4 Dec 2026 that all papers go to IEEE. ✅ done · ❌ missing (task that fixes it) · ⏳ waiting on real experiments.

| Item | Status |
|---|---|
| Ethics: every rule in ETHICS_AND_INTEGRITY.md §1 met; *Ethical considerations* section in the paper (authorisation, data, disclosure, residual risk) | ❌ |
| Author list and order agreed in writing (ICMJE); COI statement; AI-use statement naming every tool | ❌ – needs Keshav for author list |
| Coordinated disclosure done for any vulnerability or blind spot found (dates recorded), or N/A stated | ❌ |
| Pre-registered hypotheses and analysis plan before experiments; ≥3 independent runs; 95 % CIs and effect sizes; no benchmarking crimes | ❌ |
| Similarity check (Turnitin/iThenticate via SRMIST) run on the final PDF | ❌ |
| Internal constructive + adversarial reading (labelled in-project) done and fixes re-read; human reader (supervisor) before submission | ❌ |
| Legal points in LEGAL_NOTES.md confirmed in writing by SRMIST legal cell or guide | ❌ Keshav |
| Supervisor review reply recorded in SUPERVISOR_REVIEW.md (decision + must-fix list) | ❌ Keshav |
| Artifact: tagged release, pinned deps, one-command reproduction, figure/table → script map, DOI archive downloaded and checked | ❌ |
| Length: full version ≤11 pages and condensed version 7–8 pages both build from one source (`\longonly`/`\shortonly`); page counts recorded here – see PAPER_LENGTH_PLAN.md | ❌ |
| Official template and page limit applied (TIFS: IEEEtran journal, 10-pt; ≤13 pages first submission, ≤16 revised; supplementary ≤6 pages) | ❌ – apply when the paper skeleton is written (see docs/paper/IEEE_AUTHOR_GUIDELINES.md) |
| Abstract 150–250 words, no abbreviations, equations or references | ❌ |
| EDICS categories chosen | ❌ |
| AI-generated content disclosed in Acknowledgments | ❌ |
| Anonymisation | ✅ not required – TIFS uses single-anonymized review |
| Novelty claim against closest prior work (ProvMark; Michael et al. 2020; Mohammed et al. 2026; Houssel et al. 2026) | ❌ – task 9 |
| Complete related work | ❌ – task 9 (current list in docs/REFERENCES.md is targeted, not systematic) |
| Threat model and assumptions (what the investigator sees, oracle independence, kernel trust) | ❌ – task 8 |
| Reproducible methodology (harness, rules, paired generator, oracle) | ❌ – tasks 3–5 |
| Baselines (e.g. ProvMark-style single-run comparison) | ❌ – task 7 |
| Statistics: repeated runs, 95% CIs, effect sizes | ⏳ – needs real captures (task 10) |
| Threats to validity and limitations | ❌ – write after task 7 |
| Ethics and legal statement (own VM, no third-party systems) | ❌ – short section, any time |
| Data and code availability, reproducibility artifact | ❌ – code public here; artifact after experiments |
| Publication-quality figures | ⏳ – after experiments |
| Every reference verified | ✅ for docs/REFERENCES.md entries (OpenAlex/arXiv, 2 Dec 2026); re-check before submission |
| Title and abstract within limits | ❌ – after venue |

## Recorded 3 Dec 2026
- Page counts: full 4, condensed 4 (IEEEtran journal). Template applied.
- 9 Dec 2026: references updated under the 2021+ rule (3 replaced, 13 originals kept; see docs/REFERENCES.md). Rebuilt: full 4 pages, condensed 4 pages, no undefined citations.
- Abstract 210 words (TIFS 150–250), no equations or citations; it contains the abbreviation "eBPF" (a proper name; TIFS rule on abbreviations: to confirm).
- Pre-registration: EXPERIMENT_PLAN.md drafted 3 Dec 2026; not frozen (Keshav fills the [Keshav: …] fields, then records date + commit).
