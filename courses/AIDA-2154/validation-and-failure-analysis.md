# AIDA 2154 validation and failure analysis

## Executed check

The GDAL/Shapely workflow processed all 132 official LGAs in the documented GIS-enabled Python environment. It checked the polygon count, unique LGA codes, matching raster CRS and dimensions, valid pixels, and one-to-one matching against the existing Green % table.

## Results

After the GGC NoData value (3) was excluded from each valid-pixel denominator, the recomputed GGC Green % matched the existing table for all 132 LGAs: mean difference 0.00 percentage points, MAE 0.00, and maximum absolute difference 0.00. The earlier mean absolute difference of 2.28 percentage points and maximum difference of 18.24 percentage points were caused by treating the GGC NoData value as a valid non-green pixel. The corrected run produced 132 unique LGA records and completed in 15.29 seconds.

The independent vegetation-index raster was summarised as an LGA mean and median. After the correction, the mean absolute difference between GGC Green % rank and vegetation-index mean rank was 0.061 percentile points, with a maximum of 0.265. This is a consistency diagnostic, not ground truth. The largest rank disagreements are listed in `outputs/representative_failure_cases.csv`; Falher and Flagstaff County are the largest rank cases. Cold Lake is no longer a Green % disagreement case: its corrected GGC Green % is 99.622716%, matching the existing table to rounding precision.

Urban-dominant LGAs had a smaller mean absolute rank difference (0.033) than non-urban-dominant LGAs (0.074). This subgroup pattern is descriptive and should not be interpreted as proof that the image method is more accurate in urban areas.

## Failure rule

If an LGA has no valid pixels, the raster CRS or dimensions do not match, or the one-to-one LGA join fails, the script stops. The release review rule is: any Green % absolute difference greater than 5 percentage points requires inspection, and any case greater than 10 percentage points blocks downstream use until the polygon, raster coverage, class definition, and NoData handling are reviewed. The corrected run has no Green % cases above either threshold. Rank disagreements remain descriptive image-consistency checks and do not establish ground truth.
