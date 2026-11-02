# AIDA 2154 validation and failure analysis

## Executed check

The GDAL/Shapely workflow processed all 132 official LGAs in the local QGIS 3.44.14 Python environment. It checked the polygon count, unique LGA codes, matching raster CRS and dimensions, valid pixels, and one-to-one matching against the existing Green % table.

## Results

The recomputed GGC Green % differs from the existing table by a mean of -2.28 percentage points, with mean absolute difference 2.28 and maximum absolute difference 18.24 percentage points. These differences are important quality evidence: the existing table should not be treated as automatically identical to a fresh implementation.

The independent vegetation-index raster was summarised as an LGA mean and median. The mean absolute difference between GGC Green % rank and vegetation-index mean rank was 0.101 percentile points, with a maximum of 0.462. This is a consistency diagnostic, not ground truth. The largest rank disagreements are listed in `outputs/representative_failure_cases.csv`; Cold Lake is the largest case.

Urban-dominant LGAs had a smaller mean absolute rank difference (0.033) than non-urban-dominant LGAs (0.131). This subgroup pattern is descriptive and should not be interpreted as proof that the image method is more accurate in urban areas.

## Failure rule

If an LGA has no valid pixels, the raster CRS or dimensions do not match, or the one-to-one LGA join fails, the script stops. If disagreement is large, inspect the polygon, raster coverage, class definition, and NoData handling before using the result in AIDA 2156 or AIDA 2362.
