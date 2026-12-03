# Final presentation and demo notes

Use `streamlit run streamlit_app/app.py` for the final interactive walkthrough. The app is a presentation layer; the reproducible evidence remains in the three course folders.

Present the working project in class during Week 14 or Week 15, as scheduled by the instructor. Complete all project work by the end of Week 15. No project activity is scheduled in Week 16.

- **Problem and intended user:** A researcher or instructor needs a reproducible, area-level view of 2023 greenness across Alberta LGAs for teaching and exploratory review; the package does not estimate individual exposure or cause.
- **Working workflow or output to demonstrate:** Start on Overview, then show the AIDA 2154 NoData correction, the AIDA 2156 sensitivity chart, the AIDA 2362 map/table view, and the Workflow and evidence page.
- **Evidence supporting the main finding:** `courses/AIDA-2154/outputs/image_validation_metrics.csv`, `courses/AIDA-2156/output/sensitivity-results.csv`, and `courses/AIDA-2362/gis-decision-brief.md`.
- **Important limitation:** Do not conclude that raster Green % measures usable green-space access, individual exposure, disease causality, or a community ranking; the two image products may share upstream sources.
- **Next responsible step:** Complete the AIDA 2362 changed-variable sensitivity rerun and review its changed IDs/counts before any downstream interpretation.
- **Course connections:** 2154 validates the image-derived measurement, 2156 explores area-level associations, and 2362 packages the GIS decision evidence; each course keeps its own unit, claim boundary, and release gate.
- **Presentation questions to prepare for:** Explain the NoData correction, the 2156 urban-slice instability, the 2362 sensitivity variable, and why the release is teaching/research-only.
