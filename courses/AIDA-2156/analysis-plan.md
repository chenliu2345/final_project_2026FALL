# AIDA 2156 analysis plan

## Decision and audience

This exploratory study is for a reader who needs to understand whether 2023 greenness and chronic-disease prevalence show consistent area-level patterns across Alberta's 132 official Local Geographic Areas (LGAs). It supports prioritising questions for further environmental-health research; it does not set clinical, funding, or land-management thresholds.

## Bounded question

Across the 132 Alberta LGAs in 2023, how does the LGA-level percentage classified as green relate to age-standardized prevalence rates for diabetes, hypertension, COPD, and ischemic heart disease? Do descriptive patterns differ between urban-dominant and non-urban-dominant LGAs?

## Unit, denominator, and period

- Unit: one official Alberta LGA.
- Exposure: `Green %`, the percentage of valid raster pixels classified as green.
- Outcomes: age-standardized prevalence rate (%) for the four named diseases.
- Period: 2023 greenness joined to the available 2023 health table.
- Denominator: valid raster pixels for Green % and the population denominator used by the published age-standardized prevalence measure. These denominators are not interchangeable.

## Analysis and claims

Primary summaries are distributions, Pearson correlations, Spearman rank correlations, simple linear slopes, and urban-group summaries. Bootstrap intervals describe resampling variation under an approximate independent-LGA assumption. A 5-nearest-neighbour Moran diagnostic is reported because nearby LGAs may not be independent.

All four outcomes and both planned urban groups are retained. Multiple outcomes and subgroup comparisons are exploratory. No result is selected only because it has the smallest p-value, and no causal claim is made.

## Sensitivity and stop rules

The analysis compares all LGAs with (1) trimming the lowest and highest 5% of Green % and (2) separate urban-dominant and non-urban-dominant subsets. If direction or practical interpretation changes across specifications, the result is reported as unstable. Stop if the 132-record join, year, ranges, or missingness checks fail.

## Reproduction

Run `python analysis/.eda_scripts/run_aida2156_eda.py` from `courses/AIDA-2156/`, then `python analysis/tests_or_assertions.py`. The script writes figures, tables, sensitivity results, spatial-dependence diagnostics, and a refreshed summary into `output/`.
