# AIDA 2154 model and data card

## System

This is a deterministic zonal image-analysis prototype. The baseline labels a pixel green when the GGC categorical raster value equals 2, then aggregates the proportion of valid green pixels within each LGA. The comparison summarises the second raster as a valid-pixel mean and median and compares LGA ranks. No unverified NDVI threshold is treated as truth.

## Intended use

Use the outputs to inspect and validate an area-level greenness measure for the shared Alberta LGA study. The output can support exploratory environmental-health analysis and GIS quality checks.

## Non-use

Do not use the output to infer individual exposure, diagnose disease, rank communities, or claim that greenness causes chronic-disease differences. Do not treat agreement with the second raster as ground truth.

## Performance and failure

The script records per-LGA valid-pixel counts, differences from the existing table, index summaries, subgroup results, rank differences, and the ten largest disagreement cases. A release decision requires reviewing those failure cases and checking source permissions. The workflow has been executed in the local QGIS 3.44.14 Python environment for all 132 LGAs.
