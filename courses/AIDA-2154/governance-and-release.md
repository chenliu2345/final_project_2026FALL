# AIDA 2154 governance and release

The prototype uses area-level polygons and public or instructor-approved raster inputs. It does not use personal recordings, personal health data, or sensitive locations. Source licences, retrieval/version information, CRS, pixel size, and class definitions must remain in the release package.

The release recommendation is conditional: release only as a teaching prototype after a clean GDAL/Shapely run, review of the largest rank-disagreement cases, confirmation of source redistribution rights, and documentation of uncertainty. The corrected run excludes GGC NoData value 3 and has zero Green % difference from the existing table across 132 LGAs; this resolves the earlier 18.24 percentage-point Cold Lake discrepancy but does not make the independent vegetation-index raster ground truth. Any future Green % discrepancy above 5 percentage points requires inspection, and above 10 percentage points blocks downstream use until resolved. Withhold operational use for public-health or land-management decisions.

## Responsible-use risk review

- **Bias and representation:** a 230 m pixel and the GGC class definition can represent natural, agricultural, and built environments differently across urban, rural, and Indigenous communities. Report the `URBAN` slice and disagreement cases; do not rank communities or infer individual exposure.
- **Accessibility:** release the exact CSV/table equivalent beside the notebook and maps, use descriptive headings and plain-language limits, and do not make the colour map the only way to access a result. A screen-reader user must be able to obtain the same LGA values from the table.
- **Security and privacy:** keep the workflow limited to public area-level inputs, never commit credentials or local absolute paths, validate input file types before processing, and treat unexpected files or macros as untrusted. The package contains no personal health records or personal locations.
