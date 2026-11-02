# AIDA 2154 image-analysis plan

## Bounded task

Build a reproducible, CPU-bounded image-analysis prototype that estimates the percentage of each of Alberta's 132 official LGAs classified as green in 2023. The task is measurement validation, not individual classification and not a deployed public-health system.

## Inputs

- `shared-resources/data/raw/alberta_lga_official.geojson`: 132 official LGA polygons.
- `shared-resources/data/raw/ggc_cvg_2023.tif`: 2023 categorical green/grey classification raster. The existing project workflow defines raster class `2` as green.
- `shared-resources/andvi_mivdn_2023/andvi_mivdn_2023.tif`: 2023 float vegetation-index raster used as an independent image-derived reference.

Both rasters are documented as 230 m NAD83 / Alberta Albers products in the local metadata. The analysis uses the same LGA polygons and calculates zonal pixel summaries after transforming polygons to the raster CRS.

## Baseline and validation approach

The baseline is the existing GGC classification: Green % = green-class pixels / valid pixels × 100. The validation measure is the valid-pixel mean and median of the independent vegetation-index raster within each LGA, plus rank agreement with GGC Green %. The local metadata does not establish a conventional NDVI scale, so the analysis does not impose unverified 0.20/0.30 thresholds. The script excludes the very negative NoData value and records the largest rank disagreements.

The unit of evaluation is the LGA, not an individual pixel. The script records valid-pixel counts, missing/empty zones, baseline differences, rank differences, and the largest disagreement cases. It also reports results by the official `URBAN` field so that failures are not hidden by the large rural group.

## Checks and limits

Before summarising results, the script checks raster CRS alignment, pixel dimensions, polygon count, unique LGA codes, valid counts, and the expected output count of 132. It does not tune a predictive model. Index rank agreement is a measurement-consistency diagnostic, not ground truth. A 230 m raster can mix land covers within an LGA, and the GGC class definition may include natural and agricultural land.

## Reproduction

Run `python src/run_aida2154_image_baseline.py` from `courses/AIDA-2154/` in the QGIS Python environment with GDAL, Shapely, numpy, and pandas. The script writes per-LGA validation results, overall metrics, failure cases, and a run log to `outputs/`. The repository's base Python environment does not include the GIS libraries; QGIS 3.44.14 supplies them.
