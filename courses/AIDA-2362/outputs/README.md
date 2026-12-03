# AIDA 2362 GIS outputs

The main release-candidate output is `lga_green_health_green_pixels_2023.gpkg`. It contains 132 official Alberta LGA features with raster-derived Green pixel counts and percentage plus the 2023 chronic-disease fields.

The matching text/table equivalent is `lga_green_health_green_pixels_2023.csv`.

## Changed-variable sensitivity check

`sensitivity-check.md` and `sensitivity-check.csv` record the predeclared changed-variable check. The baseline uses the project rule `Green = raster value 2`; the changed specification uses `Green = raster values 1 or 2` while keeping the same 132 boundaries, pixel-centre rule, CRS, and health join. This changes the classification variable rather than selectively changing LGAs. The changed IDs, counts, percentage differences, and any decision-impact flag must be reviewed before interpreting a spatial pattern.

Key fields:

- `green_count`: number of valid raster pixels intersecting each LGA;
- `green_sum`: number of Green pixels, where the binary raster value is 1;
- `green_pct`: `green_sum / green_count * 100`;
- `Diabetes %`, `Hypertension %`, `COPD %`, and `IHD %`: 2023 age-standardized prevalence fields.

The binary raster `ggc_green_binary_2023.tif` is a local derived intermediate and is excluded from GitHub because it is approximately 1 GB. The QGIS project references it through a relative path for local use.
