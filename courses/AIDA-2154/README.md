# AIDA 2154 — Alberta LGA greenness image-analysis package

This folder is the course-specific image-analysis evidence package for the shared Alberta LGA project. It is not a generic assignment brief.

## Decision and boundary

The package answers one bounded question: can the 2023 GGC raster provide a reproducible LGA-level Green % baseline, and how consistent is it with a second vegetation-index raster? The intended user is a researcher or instructor reviewing an area-level measurement. The output must not be used for clinical decisions, individual exposure, community ranking, or operational land-management decisions.

## Evidence package

- `src/run_aida2154_image_baseline.py`: deterministic CPU-bounded workflow for all 132 official LGAs.
- `outputs/`: refreshed metrics, per-LGA validation, failure cases, and clean run log.
- `analysis-plan.md`: predeclared metrics, leakage controls, and the limitations of the two upstream rasters.
- `model-and-data-card.md`, `governance-and-release.md`, `ai-use-declaration.md`: evidence, risk review, release conditions, and human verification.
- `AIDA2154_Image_Analysis.ipynb`: guided results viewer; open it with standard Python/Jupyter after the GIS workflow and assertions have completed.

## Reproduce and release rule

From this folder, use a GIS-enabled Python environment to run `python src/run_aida2154_image_baseline.py`, then run `python src/tests_or_assertions.py`. Confirm 132 LGAs, zero unexpected baseline differences, and review `outputs/representative_failure_cases.csv` before release. The notebook can then be opened with standard Python/Jupyter to display the saved outputs. The independent raster is a consistency check only; its possible shared upstream lineage is documented in `analysis-plan.md`.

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

Keep these items under `courses/AIDA-2154/` as the repository evidence for the D2L link submission:

- authorized data documentation, provenance, and a data-selection/permission record;
- reproducible computer-vision code and CPU-bounded run instructions;
- a simple baseline and selected approach, with reason for the choice;
- fixed split and explicit leakage controls; predeclared metrics and evaluation protocol;
- evaluation results, error/slice analysis, compute/performance evidence, and representative failures;
- limitations, bias/privacy/consent/authority/licensing/accessibility/security review, and a human-review rule;
- model/data card, bounded enterprise recommendation, AI-use declaration and verification, and retrospective;
- clean package manifest, presentation/demo notes, AI declaration, and retrospective. Peer review is submitted separately through the course peer-review process.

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

Submit one short text file containing the private final-project repository link to the AIDA 2154 D2L Final Professional Project assignment. No project ZIP is required for this course. The repository must make the image documentation, preparation, baseline, workflow, evaluation, failures, responsible-use recommendation, and reproduction instructions easy to find. Present the working project in class in Week 14 or Week 15 and explain one result, the validation evidence, a limitation, and the human-review decision.

## Shared project dates and class activities

The current D2L instructions define the due date, late window, and peer-review process. Follow those instructions for the repository-link text file and separate peer-review submission.
