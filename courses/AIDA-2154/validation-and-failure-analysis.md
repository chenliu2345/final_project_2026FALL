# AIDA 2154 validation and failure analysis

## Executed check

The GDAL/Shapely workflow processed all 132 official LGAs in the documented GIS-enabled Python environment. It checked the polygon count, unique LGA codes, matching raster CRS and dimensions, valid pixels, and one-to-one matching against the existing Green % table.

## Results

After the GGC NoData value (3) was excluded from each valid-pixel denominator, the recomputed GGC Green % matched the existing table for all 132 LGAs: mean difference 0.00 percentage points, MAE 0.00, and maximum absolute difference 0.00. The earlier mean absolute difference of 2.28 percentage points and maximum difference of 18.24 percentage points were caused by treating the GGC NoData value as a valid non-green pixel. The corrected run produced 132 unique LGA records and completed in 16.49 seconds.

The independent vegetation-index raster was summarised as an LGA mean and median. After the correction, the mean absolute difference between GGC Green % rank and vegetation-index mean rank was 0.061 percentile points, with a maximum of 0.265. This is a consistency diagnostic, not ground truth. The largest rank disagreements are listed in `outputs/representative_failure_cases.csv`; Falher and Flagstaff County are the largest rank cases. Cold Lake is no longer a Green % disagreement case: its corrected GGC Green % is 99.622716%, matching the existing table to rounding precision.

## Case interpretation: Falher and Flagstaff County

The Falher and Flagstaff County cases are rank disagreements between two different measurements, not failures of the Green % calculation. Falher has GGC Green % = 99.881499%, 54,008 valid pixels, GGC rank = 0.863636, and vegetation-index mean rank = 0.598485, producing an absolute rank difference of 0.265152. Flagstaff County has GGC Green % = 99.877145%, 77,327 valid pixels, GGC rank = 0.856061, and vegetation-index mean rank = 0.621212, producing a difference of 0.234848. Both use the same valid-pixel denominator for the two rasters and have zero baseline difference from the existing Green % table, so the old Cold Lake/NoData explanation does not apply.

The likely measurement explanation is a near-ceiling effect in the categorical GGC percentage: 26 of 132 LGAs have GGC Green % at or above 99.8%, so small differences in the number of non-green pixels place several LGAs near the top of the GGC ranking. The continuous vegetation-index mean can still distinguish vegetation intensity or mixed-pixel composition within areas that GGC classifies almost entirely as Green. Falher and Flagstaff County therefore rank high on GGC Green % but only around the 60th percentile on the index-mean ranking. This is an interpretation of the observed metrics, not evidence that either raster is correct or that the areas have a particular land-cover cause. The cases remain a reason to report both measures and avoid treating rank agreement as ground truth.

Urban-dominant LGAs had a smaller mean absolute rank difference (0.033) than non-urban-dominant LGAs (0.074). This subgroup pattern is descriptive and should not be interpreted as proof that the image method is more accurate in urban areas.

## Failure rule

If an LGA has no valid pixels, the raster CRS or dimensions do not match, or the one-to-one LGA join fails, the script stops. The release review rule is: any Green % absolute difference greater than 5 percentage points requires inspection, and any case greater than 10 percentage points blocks downstream use until the polygon, raster coverage, class definition, and NoData handling are reviewed. The corrected run has no Green % cases above either threshold. Rank disagreements remain descriptive image-consistency checks and do not establish ground truth.
