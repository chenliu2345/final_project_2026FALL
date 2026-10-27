# AIDA 2154 Final Professional Project — Computer Vision

**Individual assessment · 25% of the AIDA 2154 course grade**

## Purpose and boundary

Develop a bounded, reproducible computer-vision or image-analysis prototype that supports the project question, “Greenness and Chronic Disease Prevalence across Alberta Local Geographic Areas.” The contribution should focus on extracting or validating a greenness measure from approved imagery or image-derived inputs for the 132 Alberta LGAs. Use only permitted public or course-approved data and keep the implementation CPU-bounded. This is a teaching prototype, not a deployed public-health or land-management system. Do not claim that image-derived greenness proves a causal health effect or that the result is operationally ready.

## How to approach the work

1. **Frame one image-analysis decision.** Name the user, decision, image or image-derived task, intended use and non-use, and the consequence of an incorrect greenness estimate or classification.
2. **Confirm data authority and feasibility.** Document dataset source, permission/licence, consent/privacy, file identity, labels, and compute limits before substantive analysis.
3. **Plan validation before tuning.** Fix a defensible train/validation/test split and leakage controls; state metrics and error slices before comparing approaches.
4. **Build a simple baseline.** Implement a transparent baseline and the chosen approach; use repeatable commands, fixed seeds where applicable, and record code/data/model identities.
5. **Inspect performance and failure.** Report suitable metrics, meaningful slices, representative failures, runtime/memory/CPU evidence, and the conditions where the system should defer to a person.
6. **Review responsible use.** Address bias, privacy, consent/authority, licensing, accessibility, security, uncertainty, limitations, and a human-review rule.
7. **Make a bounded enterprise recommendation.** State whether to release, redesign, or withhold the prototype, the conditions for any pilot, and what further evidence is required.

## Required final deliverables

Keep these items under `courses/AIDA-2154/` and use the clean project package required by D2L:

- authorized data documentation, provenance, and a data-selection/permission record;
- reproducible computer-vision code and CPU-bounded run instructions;
- a simple baseline and selected approach, with reason for the choice;
- fixed split and explicit leakage controls; predeclared metrics and evaluation protocol;
- evaluation results, error/slice analysis, compute/performance evidence, and representative failures;
- limitations, bias/privacy/consent/authority/licensing/accessibility/security review, and a human-review rule;
- model/data card, bounded enterprise recommendation, AI-use declaration and verification, and retrospective;
- peer-review record and response; release checklist, clean package manifest, and presentation/demo notes.

The published course rubric totals 25 marks: problem framing/data authority/evidence plan (4), implementation/baseline/selected approach and tested package (7), validation/leakage/metrics/errors/performance (6), responsible-use/model/data documentation/human review/recommendation (5), demonstration/defence/AI declaration/retrospective/release (3). Formative project gates do not add a separate grade.

## How progress is checked

Use `project-progress.md` to show evidence and the next action at each formative gate. These checks measure whether the project is becoming more bounded, reproducible, validated, and safe to interpret; they do not create extra graded weights.

- **Week 6 — scope/data permission:** decision, boundary, authorized data, licence/privacy/consent, compute limits.
- **Week 8 — evidence plan/design:** baseline, chosen approach, split/leakage controls, metrics, slices, experiment plan, safe-failure rule.
- **Week 10 — prototype:** clean command, environment/seed, data/model identities, first baseline and approach output.
- **Week 12 — validation/responsibility:** validation plan/results, error slices, runtime, risks, limits, human review.
- **Week 14 — release candidate:** frozen candidate manifest, model/data card, peer review and response, unresolved-risk list.
- **Week 15 — release readiness:** clean extraction/run, checksums, final recommendation, retrospective, and individual demonstration/defence. Finish by the end of Week 15; no Week 16 project or final-exam activity is scheduled.

## Submission and presentation

Submit the clean course package through the AIDA 2154 D2L Final Professional Project assignment and include the repository evidence requested there. Present the working project in class in Week 14 or Week 15. Explain one result, the validation evidence, a limitation, and the human-review decision. Weekly graded labs remain separate.

## Shared project dates and class activities

The final project is due in D2L on **December 7, 2026**. Check the course assignment for the exact time and required package. In-class presentations take place during Week 14 or Week 15; the presentation schedule will be posted in D2L. Each student will review at least one assigned classmate's repository or code plan and submit the peer-review template in D2L. The peer-review schedule and template will be posted in D2L. Complete all project work by the end of Week 15.
