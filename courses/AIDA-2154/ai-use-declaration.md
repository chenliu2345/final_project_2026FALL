# AI-use declaration

AI assistance was used to help structure the image-analysis plan, validation checklist, and reproducible script. The student remains responsible for confirming raster metadata, class definitions, source permissions, execution results, failure cases, and the final bounded recommendation. No performance claim should be made without executing the script and reviewing its saved outputs.

## Scope of AI assistance

AI was used for drafting and editing plan language, organizing the evidence checklist, suggesting testable assertions, and reviewing wording for leakage, bias, accessibility, security, and release limits. AI did not select the data, define the Green class, execute the GIS workflow, approve source permissions, or make the release decision.

## Human verification record

- [x] I inspected the two raster identities, CRS, dimensions, NoData values, and the declared green class before accepting the run.
- [x] I executed `src/run_aida2154_image_baseline.py` from the course folder and checked that 132 LGAs were processed.
- [x] I reviewed `outputs/image_validation_metrics.csv` and `outputs/representative_failure_cases.csv`, including the former Cold Lake discrepancy.
- [x] I checked the notebook's displayed tables against the refreshed CSV outputs and confirmed that the notebook contains no machine-specific input path.
- [x] I reviewed the leakage controls, upstream raster relatedness, accessibility, bias, security, and release limits documented in the project files.
- [x] I checked the final manifest against the files intended for the AIDA 2154 submission and excluded credentials, caches, local environments, and machine-specific paths.
- [x] I reviewed this declaration and accept responsibility for the analysis, interpretation, and final submission.
