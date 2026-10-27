# AIDA 2156 EDA Summary

## Data check

- Observations: 132 LGA-level records
- Missing values in the analysis table: 0
- Urban-dominant definition: METRO or URBAN
- Urban-dominant LGAs: 40
- Non-urban-dominant LGAs: 92

## Main descriptive results

- Green %: mean 74.52, median 88.62, range 3.64 to 99.98.
- NON-URBAN-DOMINANT: n=92, mean Green %=87.77.
- URBAN-DOMINANT: n=40, mean Green %=44.03.

## Association results

See `eda_correlation_regression_results.csv` for the complete results.
- Diabetes: Pearson r=0.069; Spearman rho=0.172; R-squared=0.005.
- Hypertension: Pearson r=0.227; Spearman rho=0.358; R-squared=0.052.
- COPD: Pearson r=0.376; Spearman rho=0.538; R-squared=0.142.
- Ischemic heart disease: Pearson r=0.355; Spearman rho=0.591; R-squared=0.126.

## Subgroup results

Subgroup correlations are exploratory and are reported separately in `eda_subgroup_correlation_results.csv`.
- URBAN-DOMINANT (n=40):
  - Diabetes: Pearson r=0.144; Spearman rho=0.136.
  - Hypertension: Pearson r=0.128; Spearman rho=0.111.
  - COPD: Pearson r=0.082; Spearman rho=0.013.
  - Ischemic heart disease: Pearson r=0.047; Spearman rho=0.201.
- NON-URBAN-DOMINANT (n=92):
  - Diabetes: Pearson r=0.149; Spearman rho=0.391.
  - Hypertension: Pearson r=0.070; Spearman rho=0.409.
  - COPD: Pearson r=0.300; Spearman rho=0.635.
  - Ischemic heart disease: Pearson r=0.118; Spearman rho=0.533.

## Interpretation limits

These are exploratory, area-level associations. They do not show that greenness causes differences in disease prevalence.
The Green % measure includes natural and agricultural land, especially in large rural LGAs, and may not represent residents' access to usable green space.
Urban and non-urban comparisons should be interpreted as exploratory because the groups are unequal in size and differ in many ways beyond greenness.
