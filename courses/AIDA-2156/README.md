# AIDA 2156 Final Professional Project — EDA Decision Study

**Individual assessment · 25% of the AIDA 2156 course grade**

## Purpose and project case

Complete an individual, evidence-led exploratory data analysis for the approved project question, “Greenness and Chronic Disease Prevalence across Alberta Local Geographic Areas.” The unit of analysis is the 132 official Alberta Local Geographic Areas, using the available 2023 green percentage and chronic-disease prevalence measures. The analysis should describe patterns, associations, subgroup differences, uncertainty, and data limitations; it must not claim that greenness causes or prevents chronic disease unless a design supports that conclusion. Public or otherwise explicitly permitted external data may be used when its source, licence, version, and provenance are documented.

## How to approach the work

1. **Define the decision and unit.** Name the audience, decision, population, period, observation unit, denominator, practical criterion, and stop rules. Keep a dated change record.
2. **Establish data authority and quality.** Record source, permission, grain, units, missing codes, provenance, privacy review, and data dictionary. Validate keys, ranges, missingness, and transformations.
3. **Plan claims before writing conclusions.** Link each decision-bearing claim to its source fields, checks, method, output, uncertainty, sensitivity, and limitation.
4. **Explore before deciding.** Examine distributions, relationships, subgroups, unusual cases, missingness, and reasonable alternatives. Record why each view answers the decision question.
5. **Quantify uncertainty and practical meaning.** Report estimates, intervals/uncertainty, effect sizes, sample structure, assumptions, dependence/multiplicity or selection concerns where relevant, and non-causal limits. A p-value alone is not sufficient.
6. **Test whether the decision changes.** Compare at least two consequential changed specifications, including one concerning missingness, outliers, dependence, measurement, or inclusion. State whether the takeaway changes or remains stable.
7. **Communicate accessibly and govern release.** Provide a report or app plus equivalent values in a table and text/static access notes; document governance, privacy, limitations, AI use, and release/redesign/withhold decision.

## Required final deliverables

Keep the evidence in `courses/AIDA-2156/`. The final clean ZIP must contain:

- `analysis-plan.md`: bounded question/decision, audience, unit, period, denominator, practical criterion, claim plan, stop rules, and dated changes;
- `data/data-dictionary.csv` and `data/provenance.txt`: authorized input, grain, units, missing codes, source/version, permission, privacy review, synthetic/external status, and checksum;
- `analysis/analysis.py` or a documented notebook with reproducible cleaning and EDA, plus `analysis/tests_or_assertions.py` or equivalent checks;
- `claim-evidence-index.csv`: each decision claim linked to fields, quality checks, method, output, uncertainty, sensitivity, limitation, and release status;
- `output/`: labelled figures/tables, validation evidence, clean-run log, and `sensitivity-results.csv` with at least two changed specifications and decision impact;
- `app-or-report/`: explanatory report or local app, equivalent values in a table, and accessibility notes for keyboard/non-colour/static access and text alternatives;
- `governance-and-release.md`, `limitations-and-next-evidence.md`, `ai-use-declaration.md`, `retrospective.md`, and `peer-review.md`;
- exact environment lock(s), `submission-manifest.txt`, README/run instructions, and all permitted supporting files.

A fresh copy must run using permitted inputs and leave a dated log without secrets or machine-specific paths. Exclude virtual environments, caches, credentials, connection strings, restricted/raw data, nested ZIPs, and unrelated files. Run the supplied package validator before submitting; it checks structure and hygiene, not the quality of the reasoning.

The D2L rubric totals 25% across decision framing (2.5), data quality (3.5), exploration (4), statistical reasoning (4), sensitivity (2.5), accessible communication (2.5), governance/ethics/privacy/disclosure (2), reproducibility/repository/submission hygiene (2), and individual demonstration/defence (2).

## How progress is checked

Use the shared formative checkpoints; they do not change the project weight. Bring evidence that the project is moving from a bounded question to a clean, checked, defensible decision artifact.

- **Week 6 — question/access:** plan, unit/denominator, practical criterion, data permission, and stop rules.
- **Week 8 — data/quality:** inventory, dictionary, provenance, validation, and initial exploration design.
- **Week 10 — exploration/claim map:** repeatable initial analysis, first output, and claim-evidence links.
- **Week 12 — sensitivity/limitations:** two consequential alternative specifications, decision impact, uncertainty, limitations.
- **Week 14 — release/peer review:** clean-run candidate, accessible equivalent, governance checks, peer feedback and response.
- **Week 15 — final readiness:** validated final package, manifest, clean run, presentation, and technical defence. Finish by the end of Week 15; there is no Week 16 project or final-exam activity.

## Submission and presentation

Submit the final ZIP and present in class during Week 14 or Week 15, as scheduled. D2L is the official submission and grade location. Git is useful for private version history but does not replace the required D2L package. Keep weekly graded labs separate.

## Shared project dates and class activities

The final project is due in D2L on **December 7, 2026**. Check the course assignment for the exact time and required package. In-class presentations take place during Week 14 or Week 15; the presentation schedule will be posted in D2L. Each student will review at least one assigned classmate's repository or code plan and submit the peer-review template in D2L. The peer-review schedule and template will be posted in D2L. Complete all project work by the end of Week 15.
