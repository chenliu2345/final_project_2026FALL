# AIDA 2156 clean-run log

- Command: `python analysis/.eda_scripts/run_aida2156_eda.py`
- Checks: `python analysis/tests_or_assertions.py`
- Input: `data/aida2156_eda_ready_2023.csv`
- Records checked: 132 unique LGA codes; year 2023; no missing analysis fields; all percentage fields within 0-100.
- Outputs: descriptive tables, association results, subgroup results, three PNG figures, sensitivity results, spatial-dependence diagnostics, summary, and claim-evidence index.
- Status: completed successfully in the local environment.
- Note: p-values are descriptive screening values calculated with a normal approximation; bootstrap intervals and sensitivity results are more important to interpretation.
