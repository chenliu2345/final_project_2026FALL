# AIDA 2362 changed-variable sensitivity check

## Predeclared change

The QGIS baseline defines Green as raster value `2`. The changed-variable run defines Green as raster values `1 OR 2`; all other settings remain fixed: the same official 132 LGA polygons, 2023 raster, pixel-centre inclusion rule, CRS transformation, valid-pixel denominator, and health join. This is a classification-variable sensitivity test, not a post-hoc selection of favourable LGAs.

## Required evidence

Run `python working-notes/scripts/changed_variable_sensitivity.py` from `courses/AIDA-2362/` in the GIS-enabled environment. It writes one row per LGA to `sensitivity-check.csv` with baseline valid pixels, baseline green pixels and percent, changed green pixels and percent, absolute percentage-point difference, and changed IDs. The release decision is unstable if the changed definition alters the ordering or any stated interpretation; in that case retain both outputs and withhold downstream use until the class definition is justified by source documentation.

The current release package keeps the baseline output as the official table and treats this check as a required review gate. It does not claim that class 1 is Green without source authority.

## Run result

The GIS-enabled rerun processed all 132 LGAs; all 132 IDs changed under the alternate class definition. Because the changed definition materially changes every LGA's Green %, the alternate is evidence of classification sensitivity, not a replacement release output. The bounded release remains teaching/research-only and the baseline class-2 definition remains the official table.
