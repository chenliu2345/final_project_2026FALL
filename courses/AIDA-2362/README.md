# AIDA 2362 Final Professional Project — GIS Decision Package

**Individual assessment · 25% of the AIDA 2362 course grade**

## Purpose and tool boundary

Build one bounded GIS decision package around the approved question, “Greenness and Chronic Disease Prevalence across Alberta Local Geographic Areas.” Use the 132 official Alberta LGAs as the spatial unit and document the 2023 greenness and health-data context. Name the intended audience, decision or interpretation supported by the maps, geographic extent, time period, map scale, and consequences of error. QGIS is the core tool. Python may extend the work, but it cannot replace the QGIS evidence chain. Do not use personal or restricted health records, identify individuals, or claim that a spatial association is causal or operationally actionable without further evidence.

## How to approach the work

1. **Set the spatial decision.** Define user/action, features and area/time included, map scale, decision threshold if appropriate, uncertainty, and no-go conditions.
2. **Check every layer.** Record source, licence/permission, date/version, CRS, coordinate units, scale, fields, and limitations. Keep the analysis within the approved Alberta LGA boundary and the documented 2023 study period.
3. **Build a reproducible QGIS chain.** Use documented processing history/model and/or code. Use stable identifiers and test joins/cardinality, geometry validity, missingness, CRS transformations, units, and output counts.
4. **Compare a baseline and changed setting.** Preserve a simple baseline and at least one changed-variable sensitivity test. Report which locations/IDs/counts move and whether the decision changes.
5. **Communicate the result accessibly.** Provide a readable decision map and an exact text/table equivalent; explain symbology, scale, uncertainty, and who should use the result.
6. **Review responsibility and release.** Address privacy, bias, community impacts, distinctions-based Indigenous authority, data licensing, limitations, implementation conditions, and what evidence would change the recommendation.
7. **Prepare the portable handoff.** Use relative paths, verify the project opens after extraction, and document the clean run and release decision.

## Required final deliverables

The course final submission is a complete, portable QGIS project package through D2L. Include:

- QGIS project file with relative/portable paths and all permitted required inputs;
- data inventory with sources, licences/permissions, metadata, CRS, units, dates, and limits;
- derived layers and a documented Processing history/model and/or code;
- checks for CRS/transformation, area of use, units, geometry validity, stable IDs/cardinality, missingness, output counts, and a clean run;
- a baseline plus at least one changed-variable sensitivity test, including changed IDs/counts and decision impact;
- accessible decision map and exact text/table equivalent;
- bounded decision brief with uncertainty, scale, limitations, implementation and no-go conditions, and next evidence;
- privacy, bias, community-impact and Indigenous-authority review; manifest, release checklist, README, and AI declaration.
- the shared functional-requirements test evidence, course contribution map, and AI-use statement required for the portable ZIP.

The shared project must identify at least 10 testable functions overall. The repository's `functional-requirements-test-register.md` records the acceptance tests and evidence paths; include that file and `scope-matrix.md` in the ZIP.

The published 25-point rubric covers decision context (3), authorized data/provenance/governance (3), reproducible QGIS workflow/validation (5), spatial analysis/sensitivity (5), accessible map/equivalent (3), uncertainty/privacy/community/authority (3), and recommendation/ZIP/AI/presentation (3). A successful processing run by itself is not sufficient release evidence.

## How progress is checked

At each checkpoint, record the evidence path and the next action in `project-progress.md`. The gates are formative and add no separate weight. Your work should show visible steps from a scoped proposal to validated spatial evidence and a portable package.

- **Week 6 — proposal/scope:** decision, unit, extent/time, scale, source permission, feasibility.
- **Week 8 — evidence plan:** layer inventory, metadata/CRS plan, processing chain, baseline and validation plan.
- **Week 10 — prototype:** working QGIS project with one initial derived layer and a reproducible process note.
- **Week 12 — validation:** geometry/CRS/ID/output checks, sensitivity comparison, limitations and corrected errors.
- **Week 14 — release candidate:** portable project, map and equivalent, metadata, privacy/governance review, peer feedback and response.
- **Week 15 — release readiness:** clean extracted package, manifest, recommendation, presentation and final handoff. Finish all work by end Week 15; there is no Week 16 project or final-exam activity.

## Submission and presentation

Submit one complete ZIP file to the AIDA 2362 D2L Final Professional Project assignment. The ZIP must contain the portable QGIS project, permitted inputs and derived layers, spatial decision plan, data/provenance evidence, processing record, baseline and changed-variable analysis, accessible maps and table equivalent, decision brief, README, manifest, AI-use statement, functional-requirements evidence, and course contribution map. Git is optional and a repository link is supplementary only; it does not replace the ZIP. Present in class during Week 14 or Week 15. Keep weekly graded labs separate.

## Shared project dates and class activities

The current D2L instructions define the due date, late window, and peer-review process. Follow those instructions for the complete ZIP and separate peer-review submission.

## Current release-candidate evidence

The current QGIS release candidate is stored in this course folder:

- Project: `Alberta_LGA_Greenness.qgz`
- Final spatial layer: `outputs/lga_green_health_green_pixels_2023.gpkg`
- Exact table equivalent: `outputs/lga_green_health_green_pixels_2023.csv`
- Processing evidence: `working-notes/processing-log/processing-history1.log` and `processing-history2.log`
- Metadata sidecar: `outputs/lga_green_health_green_pixels_2023.qmd`
- Map exports: the five PDF files in `maps/`

The final table contains 132 LGA records and includes `green_count`, `green_sum`, `green_pct`, and the four 2023 chronic-disease prevalence fields. `green_pct` is calculated as `green_sum / green_count * 100`, where raster value 2 represents Green.

The project uses relative paths. The derived binary raster `outputs/ggc_green_binary_2023.tif` is intentionally excluded from GitHub because it is approximately 1 GB; it remains available locally and should be included in the D2L package only if redistribution is permitted, or regenerated from the documented source and workflow.

The QGIS workflow is the primary evidence chain. The `validation/` folder adds
lightweight cross-tool checks: `geopandas_validation.py` checks the final
geometry, CRS, identifiers, joins, row counts, and Green-% values, while
`postgis_validation.sql` checks the imported spatial tables with PostGIS. These
checks support QGIS; they do not replace its raster zonal-statistics workflow.

The maps are descriptive area-level products. They should not be interpreted as individual exposure estimates or causal evidence.

The changed-variable sensitivity gate is documented in `outputs/sensitivity-check.md` and must be completed before a downstream interpretation. It changes the Green class definition from raster value 2 to values 1 or 2 while holding boundaries, pixel rule, CRS, denominator, and joins fixed; the output must report changed IDs/counts and whether the bounded conclusion changes.

## GIS decision brief

The bounded decision, CRS and unit justification, spatial limitations, governance review, release conditions, and no-go conditions are documented in [`gis-decision-brief.md`](gis-decision-brief.md). The raster uses NAD 1983 / Canada Albers metre units; LGA boundaries begin in EPSG:4326 and are transformed into the raster CRS for pixel-centre tests and zonal counts.
