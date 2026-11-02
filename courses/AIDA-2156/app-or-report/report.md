# Greenness and chronic disease prevalence across Alberta LGAs

## Purpose

This report describes 2023 relationships between LGA-level Green % and age-standardized prevalence rates for diabetes, hypertension, COPD, and ischemic heart disease across 132 official Alberta LGAs. It is an exploratory area-level study, not an individual-health or causal study.

## Main results

Green % had a mean of 74.52% and a median of 88.62%, with values from 3.64% to 99.98%. The 40 urban-dominant LGAs had a mean Green % of 44.03%; the 92 non-urban-dominant LGAs had a mean of 87.77%.

Pearson associations were positive for all four outcomes: diabetes r=0.069, hypertension r=0.227, COPD r=0.376, and ischemic heart disease r=0.355. Spearman correlations were diabetes 0.172, hypertension 0.358, COPD 0.538, and ischemic heart disease 0.591. Bootstrap intervals and full precision are in `../output/eda_correlation_regression_results.csv`.

## Interpretation

These values describe patterns between areas. They do not show that greenness causes higher or lower disease prevalence. Green % includes natural and agricultural land and may not measure residents' access to usable green space. Urban and non-urban LGAs differ in many characteristics beyond greenness.

## Sensitivity and uncertainty

The package compares all LGAs, a version trimming the lowest and highest 5% of Green %, and separate urban-dominant/non-urban-dominant groups. A 5-nearest-neighbour Moran diagnostic is included because nearby LGAs may not be independent. Bootstrap intervals use resampling of LGA records and should not be treated as causal population confidence intervals.

## Appropriate use

Use this package to identify descriptive patterns and questions for further environmental-health research. Do not use it to infer individual risk, rank communities, make clinical decisions, or set a policy threshold.
