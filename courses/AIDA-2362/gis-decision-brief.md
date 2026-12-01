# AIDA 2362 GIS decision brief

## Decision purpose

This package supports a researcher or GIS analyst deciding whether the 2023 LGA-level greenness layer is suitable for descriptive environmental-health exploration and teaching demonstration. It does not support individual exposure estimates, clinical decisions, community ranking, funding allocation, or operational land-management action.

## Spatial basis and coordinate reference system

The official LGA boundaries are supplied in EPSG:4326 geographic coordinates. The 2023 raster inputs use NAD 1983 / Canada Albers, an Albers equal-area projection with metre units. The workflow transforms each LGA polygon into the raster CRS before testing pixel-centre inclusion and calculating zonal counts. The equal-area projection is appropriate for comparing pixel counts and proportions across Alberta because area is preserved; the transformation is a processing step, not evidence that the raster has finer spatial accuracy than its 230 m pixels.

## What the evidence supports

- The QGIS package contains 132 LGA features, relative paths, five maps, a GeoPackage, and an exact CSV equivalent.
- GeoPandas and PostGIS checks support the recorded geometry, identifier, join, and output-count checks.
- The corrected AIDA 2154 run excludes GGC NoData value 3 and matches the existing Green % table across all 132 LGAs to the reported precision.
- The maps and table can support inspection of descriptive spatial patterns for the 2023 study period.

## Spatial limitations

The LGA is an ecological reporting unit, not a person or a uniform exposure area. The 230 m raster contains mixed pixels, and GGC class 2 combines natural and agricultural green surfaces. Green % therefore does not measure access to usable green space. Results may change with the boundary scale or classification scheme (the modifiable areal unit problem), and choropleth class breaks can change the visual impression without changing the underlying values. Nearby LGAs may also be spatially dependent. The independent vegetation-index raster is a consistency check, not ground truth.

## Governance and community review

The package uses public area-level boundaries and raster-derived measures and contains no individual health records or personal locations. Area-level publication still requires care: maps should not rank communities, imply blame, or be used to infer individual health. The final release should preserve source licences, acknowledge the limitations of public administrative boundaries, and invite human review of community context before any interpretation affecting a place or population. No distinctions-based Indigenous authority or community-specific decision should be inferred from this package; any such use would require appropriate engagement and authority beyond this technical project.

## Release decision

**Conditional release for research and teaching only.** Release the package when the clean extracted-copy test passes, permitted inputs or documented regeneration steps are included, source permissions are confirmed, and the processing chain and limitations remain with the maps and table. Do not release it as an operational decision system or use it to set a public-health threshold.

## No-go conditions and next evidence

Do not release a result for downstream interpretation if the QGIS project cannot open from a clean extracted copy, if relative paths resolve to missing inputs, if geometry/ID/join checks fail, or if a new raster-derived Green % discrepancy exceeds the AIDA 2154 review thresholds. Before any policy or community decision, obtain multi-year data, a documented ground-truth strategy, spatially appropriate uncertainty analysis, and human/community review appropriate to the decision.
