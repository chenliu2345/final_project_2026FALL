-- Lightweight PostGIS validation for the AIDA 2362 QGIS output.
--
-- Before running this file, import the two source layers into a database:
--
--   ogr2ogr -f PostgreSQL PG:"dbname=aida2362" \
--     shared-resources/data/raw/alberta_lga_official.geojson \
--     -nln public.lga_boundary -nlt PROMOTE_TO_MULTI \
--     -lco GEOMETRY_NAME=geom -overwrite
--   ogr2ogr -f PostgreSQL PG:"dbname=aida2362" \
--     courses/AIDA-2362/outputs/lga_green_health_green_pixels_2023.gpkg \
--     -nln public.lga_qgis_output -lco GEOMETRY_NAME=geom -overwrite
--
-- Then run:
--   psql "dbname=aida2362" -f courses/AIDA-2362/validation/postgis_validation.sql
--
-- The QGIS workflow remains the primary workflow. These queries validate its
-- spatial records, SRID, identifiers, and final output cardinality.

CREATE EXTENSION IF NOT EXISTS postgis;

DROP TABLE IF EXISTS validation_postgis_results;
CREATE TEMP TABLE validation_postgis_results (
    check_name text PRIMARY KEY,
    observed_value text NOT NULL,
    expected_value text NOT NULL,
    passed boolean NOT NULL
);

INSERT INTO validation_postgis_results VALUES
(
    'boundary_feature_count',
    (SELECT count(*)::text FROM public.lga_boundary),
    '132',
    (SELECT count(*) = 132 FROM public.lga_boundary)
),
(
    'qgis_output_feature_count',
    (SELECT count(*)::text FROM public.lga_qgis_output),
    '132',
    (SELECT count(*) = 132 FROM public.lga_qgis_output)
),
(
    'invalid_boundary_geometries',
    (SELECT count(*)::text FROM public.lga_boundary WHERE NOT ST_IsValid(geom)),
    '0',
    (SELECT count(*) = 0 FROM public.lga_boundary WHERE NOT ST_IsValid(geom))
),
(
    'empty_boundary_geometries',
    (SELECT count(*)::text FROM public.lga_boundary WHERE ST_IsEmpty(geom)),
    '0',
    (SELECT count(*) = 0 FROM public.lga_boundary WHERE ST_IsEmpty(geom))
),
(
    'boundary_srid_is_defined',
    (SELECT count(DISTINCT ST_SRID(geom))::text FROM public.lga_boundary),
    '1 non-zero SRID',
    (SELECT count(DISTINCT ST_SRID(geom)) = 1
            AND min(ST_SRID(geom)) <> 0
     FROM public.lga_boundary)
),
(
    'duplicate_boundary_ids',
    (SELECT count(*)::text FROM (
        SELECT "LOCAL_CODE" FROM public.lga_boundary
        GROUP BY "LOCAL_CODE" HAVING count(*) > 1
    ) duplicates),
    '0',
    (SELECT count(*) = 0 FROM (
        SELECT "LOCAL_CODE" FROM public.lga_boundary
        GROUP BY "LOCAL_CODE" HAVING count(*) > 1
    ) duplicates)
),
(
    'duplicate_qgis_ids',
    (SELECT count(*)::text FROM (
        SELECT "LOCAL_CODE" FROM public.lga_qgis_output
        GROUP BY "LOCAL_CODE" HAVING count(*) > 1
    ) duplicates),
    '0',
    (SELECT count(*) = 0 FROM (
        SELECT "LOCAL_CODE" FROM public.lga_qgis_output
        GROUP BY "LOCAL_CODE" HAVING count(*) > 1
    ) duplicates)
),
(
    'qgis_ids_missing_from_boundary',
    (SELECT count(*)::text FROM public.lga_qgis_output q
     LEFT JOIN public.lga_boundary b USING ("LOCAL_CODE")
     WHERE b."LOCAL_CODE" IS NULL),
    '0',
    (SELECT count(*) = 0 FROM public.lga_qgis_output q
     LEFT JOIN public.lga_boundary b USING ("LOCAL_CODE")
     WHERE b."LOCAL_CODE" IS NULL)
),
(
    'boundary_ids_missing_from_qgis_output',
    (SELECT count(*)::text FROM public.lga_boundary b
     LEFT JOIN public.lga_qgis_output q USING ("LOCAL_CODE")
     WHERE q."LOCAL_CODE" IS NULL),
    '0',
    (SELECT count(*) = 0 FROM public.lga_boundary b
     LEFT JOIN public.lga_qgis_output q USING ("LOCAL_CODE")
     WHERE q."LOCAL_CODE" IS NULL)
);

SELECT * FROM validation_postgis_results ORDER BY check_name;

SELECT
    count(*) AS total_checks,
    count(*) FILTER (WHERE passed) AS passed_checks,
    count(*) FILTER (WHERE NOT passed) AS failed_checks,
    bool_and(passed) AS overall_pass
FROM validation_postgis_results;
