# AI-use declaration

AI assistance was used to help structure documentation, identify validation requirements from the course brief, and draft reproducible analysis code. The student remains responsible for selecting the question, verifying source files, checking calculations, interpreting outputs, documenting limitations, and deciding which claims are appropriate. No AI-generated result is accepted without running the local script and reviewing the saved outputs.

## Scope of AI assistance

AI was used for drafting and editing the analysis-plan language, organizing the claim-evidence checklist, suggesting validation assertions, and reviewing the report for non-causal wording, accessibility, governance, and release limits. AI did not select the health outcomes, fabricate observations, execute the EDA, choose results based on p-values, or make the release decision.

## Human verification record

- [x] I checked the input data dictionary, provenance, row count (132 LGAs), key uniqueness, year, ranges, and missingness before analysis.
- [x] I ran `analysis/.eda_scripts/run_aida2156_eda.py` and then `analysis/tests_or_assertions.py` from `courses/AIDA-2156/`.
- [x] I manually reviewed `output/sensitivity-results.csv`, including the 5% trimmed and urban/non-urban specifications, and recorded that COPD and IHD weaken in the urban-dominant subset.
- [x] I checked the saved figures and report against the refreshed CSV outputs; no claim is based only on a p-value or AI-generated text.
- [x] I verified the release boundary: descriptive teaching/research artifact only, with no individual-risk, ranking, clinical, or causal claim.
- [x] I checked the final manifest against the files intended for the AIDA 2156 submission and excluded credentials, caches, local environments, machine-specific paths, and unrelated files.
- [x] I reviewed this declaration and accept responsibility for the analysis, interpretation, and final submission.
