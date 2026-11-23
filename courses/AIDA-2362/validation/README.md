# Cross-tool validation

The QGIS project is the primary AIDA 2362 workflow. These files provide small,
independent checks using GeoPandas and PostGIS.

## GeoPandas

Install the validation dependencies, then run from the repository root:

```text
python -m pip install -r courses/AIDA-2362/validation/requirements.txt
python courses/AIDA-2362/validation/geopandas_validation.py
```

The script writes `geopandas-validation-results.json` and
`geopandas-value-comparison.csv` in this folder. It checks geometry validity,
CRS, feature counts, duplicate LGA codes, join coverage, and Green-%
consistency with the final QGIS CSV.

The successful run is summarized in `geopandas-validation-results.md`.

## PostGIS

Create a database with PostGIS enabled and import the official boundary layer
and final QGIS GeoPackage layer as `public.lga_boundary` and
`public.lga_qgis_output`. The exact `ogr2ogr` commands and the `psql` command
are documented at the top of `postgis_validation.sql`.

The SQL checks feature counts, valid/non-empty geometry, SRID-ready geometry,
duplicate identifiers, and unmatched LGA IDs. It does not replace QGIS raster
zonal statistics. The SQL file is written for the pgAdmin4 Query Tool; it does
not require psql backslash commands.

The successful run is recorded in `postgis-validation-results.md`.
