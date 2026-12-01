# Functional requirements and test register

This register connects the shared final-project functions to an acceptance condition and evidence location. A requirement is marked **Pass** only when the named evidence exists and the result is interpretable. **Needs follow-up** records an honest remaining release task; it is not treated as a passing test.

| ID | Course | Functional requirement | Acceptance test | Evidence | Status |
|---|---|---|---|---|---|
| FR-01 | Shared | Define the project boundary and intended decision. | Scope names 132 Alberta LGAs, 2023, area-level use, intended user, and explicit non-use. | `project-charter.md`; `scope-matrix.md` | Pass |
| FR-02 | Shared | Document input authority and permitted use. | Each input has source, licence/permission, date or version, and limitation. | `shared-resources/data-inventory.md`; `shared-resources/provenance-and-permissions.md` | Pass with final licence check |
| FR-03 | 2154 | Process all official LGA features for image validation. | Exactly 132 features and unique LGA codes are processed. | `courses/AIDA-2154/src/tests_or_assertions.py`; `outputs/clean-run-log.md` | Pass |
| FR-04 | 2154 | Exclude raster NoData from Green % denominators. | GGC NoData value 3 is excluded; rerun completes without missing valid pixels. | `courses/AIDA-2154/src/run_aida2154_image_baseline.py`; `outputs/clean-run-log.md` | Pass |
| FR-05 | 2154 | Produce a reproducible GGC Green % table. | Output has one row per LGA and Green % equals green pixels divided by valid pixels. | `outputs/lga_green_image_validation.csv`; `outputs/image_validation_metrics.csv` | Pass |
| FR-06 | 2154 | Compare the corrected measure with the existing Green % table. | MAE and maximum absolute difference are reported for all 132 LGAs. | `outputs/image_validation_metrics.csv`; `validation-and-failure-analysis.md` | Pass |
| FR-07 | 2154 | Compare GGC rankings with an independent vegetation-index raster. | Mean and median index summaries and rank differences are reported, with no ground-truth claim. | `outputs/image_validation_metrics.csv`; `outputs/representative_failure_cases.csv` | Pass |
| FR-08 | 2154 | Identify and interpret image-validation failure cases. | Top rank disagreements are exported and the largest cases are discussed. | `outputs/representative_failure_cases.csv`; `validation-and-failure-analysis.md` | Pass for current run |
| FR-09 | 2154 | Apply a human-review rule before downstream use. | >5 pp requires inspection and >10 pp blocks use; the rule is recorded beside results. | `validation-and-failure-analysis.md`; `governance-and-release.md` | Pass |
| FR-10 | 2156 | Validate the EDA input table. | 132 unique 2023 records, no missing analysis fields, and percentage ranges 0–100. | `courses/AIDA-2156/analysis/tests_or_assertions.py` | Pass |
| FR-11 | 2156 | Compute exploratory associations for four health outcomes. | Correlations, regression summaries, and bootstrap intervals are written for diabetes, hypertension, COPD, and IHD. | `courses/AIDA-2156/output/eda_correlation_regression_results.csv`; `output/AIDA2156_EDA_summary.md` | Pass |
| FR-12 | 2156 | Test sensitivity to Green % extremes and urban grouping. | Trimmed and urban-stratified results report sample sizes and whether interpretation changes. | `output/sensitivity-results.csv`; `output/AIDA2156_EDA_summary.md`; `app-or-report/report.md` | Pass |
| FR-13 | 2156 | Diagnose spatial dependence. | Five-nearest-neighbour Moran diagnostics are reported and treated as diagnostic rather than adjusted inference. | `output/spatial-dependence-diagnostics.csv`; `output/AIDA2156_EDA_summary.md` | Pass |
| FR-14 | 2362 | Produce a portable QGIS spatial package. | Project uses relative paths and contains the QGIS project, derived layer, CSV, maps, and processing evidence. | `courses/AIDA-2362/README.md`; `release-checklist.md` | Needs clean extracted-copy test |
| FR-15 | 2362 | Validate CRS, geometry, IDs, joins, and output counts. | Cross-tool checks report 132 features, valid geometry, stable IDs, and no join failures. | `courses/AIDA-2362/validation/geopandas-validation-results.md`; `validation/postgis-validation-results.md` | Pass |
| FR-16 | 2362 | Communicate maps with an exact table equivalent. | Five readable PDF maps and a 132-row CSV equivalent are provided. | `courses/AIDA-2362/maps/`; `outputs/lga_green_health_green_pixels_2023.csv` | Pass |
| FR-17 | 2362 | Explain CRS, spatial limits, governance, and release conditions. | Decision brief states projection units, MAUP/mixed-pixel limits, governance concerns, release conditions, and no-go conditions. | `courses/AIDA-2362/gis-decision-brief.md` | Pass |
| FR-18 | Shared | Link claims to reproducible evidence. | Each major claim identifies a table, figure, map, test, or limitation. | Course claim-evidence indexes; `scope-matrix.md` | Needs final cross-course audit |
| FR-19 | Shared | Provide a complete release handoff. | README, AI statement, manifest, clean-run evidence, presentation notes, and final package are present. | Course READMEs and release checklists | Needs final submission check |

## Remaining release checks

The register is complete as a cross-course evidence map, but the remaining unchecked actions are deliberately visible: run the QGIS project from a clean extracted copy, complete the final licence and input-package review, perform the cross-course claim audit, and add the final AI declaration/presentation evidence required by the course packages.
