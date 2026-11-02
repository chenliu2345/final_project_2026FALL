# AIDA 2156 EDA Summary

## Data check
- Observations: 132 official LGA-level records.
- Missing values in analysis fields: 0.
- Study year: 2023.
- Urban-dominant LGAs: 40; non-urban-dominant LGAs: 92.

## Main descriptive results
- Green % mean=74.52, median=88.62, range=3.64 to 99.98.
- NON-URBAN-DOMINANT: n=92, mean Green %=87.77.
- URBAN-DOMINANT: n=40, mean Green %=44.03.

## Association results
- Diabetes: Pearson r=0.069 (bootstrap 95% CI -0.119 to 0.235); Spearman rho=0.172.
- Hypertension: Pearson r=0.227 (bootstrap 95% CI 0.058 to 0.397); Spearman rho=0.358.
- COPD: Pearson r=0.376 (bootstrap 95% CI 0.249 to 0.491); Spearman rho=0.538.
- Ischemic heart disease: Pearson r=0.355 (bootstrap 95% CI 0.116 to 0.572); Spearman rho=0.591.

## Sensitivity and uncertainty
- Bootstrap intervals describe resampling uncertainty under an approximate independent-LGA assumption; they are not population-level causal confidence intervals.
- `sensitivity-results.csv` compares all LGAs, trimmed Green % extremes, and the two urban-group subsets.
- `spatial-dependence-diagnostics.csv` reports a 5-nearest-neighbour Moran diagnostic. Nearby LGAs may not be independent, so simple p-values should not be treated as definitive.
- The many outcomes and subgroup comparisons are exploratory and should not be presented as a single confirmatory test.

## Interpretation limits
- These are area-level associations and do not show that greenness causes differences in disease prevalence.
- Green % includes natural and agricultural land and may not represent residents' access to usable green space.
- Urban and non-urban groups differ in many characteristics beyond greenness.
