# Project scope matrix — Chen Liu

| Course | Course outcome or project component | User and decision | Bounded question | Data and permission/source | Method or tool | Evidence/output | How success or quality will be checked | Main limits/risks | Course folder and D2L submission |
|---|---|---|---|---|---|---|---|---|---|
| AIDA 2154 | Image-analysis validation | An analyst deciding whether an image-derived greenness measure is suitable for exploratory use. | Are LGA Green % results reproducible and reasonably consistent with an independent vegetation-index raster? | Official 2023 Green/grey raster, independent 2023 vegetation-index raster, and official LGA boundaries; public sources, with redistribution terms to be verified. | Deterministic raster summaries, rank comparison, subgroup checks, and failure analysis. | Validation metrics, subgroup results, failure cases, model/data card, and recommendation. | Check CRS, raster dimensions, valid pixels, 132 LGAs, IDs, and one-to-one joins. | Independent raster is not ground truth; pixels mix land covers; no individual or causal interpretation. | `courses/AIDA-2154/`; submit through the AIDA 2154 D2L final-project assignment. |
| AIDA 2156 | Exploratory data analysis | A researcher exploring whether greenness and chronic-disease prevalence show area-level patterns. | How does 2023 Green % relate to diabetes, hypertension, COPD, and IHD prevalence across 132 LGAs? | Derived Green % table and public/instructor-approved 2023 health table; area-level data only. | Descriptive statistics, correlations, bootstrap intervals, subgroup analysis, sensitivity analysis, and spatial-dependence diagnostics. | Report, figures, tables, claim-evidence index, sensitivity results, and limitations. | Check fields, ranges, missingness, join count, uncertainty, sensitivity, and non-causal wording. | One year, area-level ecological design, different denominators, spatial dependence, and confounding. | `courses/AIDA-2156/`; submit through the AIDA 2156 D2L final-project assignment. |
| AIDA 2362 | GIS decision package | A GIS user reviewing a reproducible map and spatial data package. | Can QGIS produce a checked, portable LGA greenness and health-data package for 2023? | Official LGA boundaries, Green/grey raster, derived health table, and public/instructor-approved inputs. | QGIS Processing, zonal statistics, attribute joins, maps, GeoPackage, plus lightweight GeoPandas/PostGIS validation. | QGIS project, five maps, GeoPackage, CSV equivalent, processing history, and validation scripts. | Check CRS, geometry, stable IDs, joins, counts, relative paths, and cross-tool consistency. | Maps are descriptive area-level products; source permissions and large raster packaging require review. | `courses/AIDA-2362/`; submit the complete GIS package through the AIDA 2362 D2L assignment. |

## Shared project context

- **Working project title:** Greenness and Chronic Disease Prevalence across Alberta Local Geographic Areas.
- **Shared practical problem:** Determine whether a reproducible greenness measure can support careful exploratory environmental-health analysis.
- **Project boundary:** 132 official Alberta LGAs, 2023 data, and area-level measures.
- **What is outside scope:** Individual-level exposure, diagnosis, causal inference, and operational decisions.
- **Shared inputs:** Official LGA boundaries, 2023 greenness rasters, and the 2023 chronic-disease table.
- **Integration point:** The GIS output supplies spatial measures; the image-analysis work validates the greenness measure; the EDA work studies associations. Each course keeps its own evidence and assessment.
- **Completion by end of Week 15:** Three course packages, three separate presentations, and a documented cross-tool validation layer.

## Feedback and changes

No instructor or peer feedback has been recorded in this repository yet. Add dated feedback and the resulting action when received.
