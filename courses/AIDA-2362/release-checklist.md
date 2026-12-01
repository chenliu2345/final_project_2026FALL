# AIDA 2362 release checklist

## Completed checks

- [x] QGIS project saved as `Alberta_LGA_Greenness.qgz`.
- [x] Project paths set to relative paths.
- [x] Final GeoPackage contains 132 LGA features.
- [x] Final CSV contains 132 rows and the expected Green and health fields.
- [x] `green_pct` is calculated from `green_sum / green_count * 100`.
- [x] QGIS Processing History logs are saved under `working-notes/processing-log/`.
- [x] Five PDF map layouts were exported under `maps/`.
- [x] Map notes identify the 2023 study period and area-level interpretation.
- [x] The approximately 1 GB derived binary raster is excluded from GitHub and documented for local/D2L handling.
- [x] CRS, metre units, spatial limitations, governance considerations, release conditions, and no-go conditions are documented in `gis-decision-brief.md`.

## Before D2L submission

- [ ] Open the project after copying the complete permitted package to a new folder.
- [ ] Confirm that the local raster source is included or that the documented regeneration step is available.
- [ ] Review source permissions and licence terms for every included input.
- [ ] Add the final ZIP manifest and presentation evidence.
- [ ] Confirm the decision brief remains beside the maps and table in the final package.
