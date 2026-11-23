"""Lightweight GeoPandas validation of the AIDA 2362 QGIS output.

This script does not replace the QGIS workflow. It independently checks the
boundary layer, the Green-% table, and the final QGIS CSV for geometry, CRS,
identifier, join, row-count, and value-consistency problems.

Run from the repository root with a Python environment that has geopandas and
pandas installed:

    python courses/AIDA-2362/validation/geopandas_validation.py
"""

from __future__ import annotations

import json
from pathlib import Path

import geopandas as gpd
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
BOUNDARY = ROOT / "shared-resources/data/raw/alberta_lga_official.geojson"
GREEN_TABLE = ROOT / "shared-resources/data/raw/lga_green_percentage_2023.csv"
QGIS_TABLE = ROOT / "courses/AIDA-2362/outputs/lga_green_health_green_pixels_2023.csv"
OUT_DIR = ROOT / "courses/AIDA-2362/validation"
OUT_JSON = OUT_DIR / "geopandas-validation-results.json"
OUT_CSV = OUT_DIR / "geopandas-value-comparison.csv"


def duplicate_values(frame: pd.DataFrame, column: str) -> list[str]:
    values = frame[column].dropna().astype(str)
    return sorted(values[values.duplicated()].unique().tolist())


def main() -> int:
    boundary = gpd.read_file(BOUNDARY)
    # The supplied GeoJSON has no CRS metadata. The project source is WGS 84,
    # and QGIS uses this same source interpretation before any transformation.
    if boundary.crs is None:
        boundary = boundary.set_crs("EPSG:4326", allow_override=True)

    green = pd.read_csv(GREEN_TABLE, encoding="utf-8-sig")
    qgis = pd.read_csv(QGIS_TABLE, encoding="utf-8-sig")

    required_boundary = {"LOCAL_CODE", "LOCAL_NAME", "geometry"}
    missing_boundary = sorted(required_boundary - set(boundary.columns))
    if missing_boundary:
        raise ValueError(f"Boundary is missing columns: {missing_boundary}")

    required_green = {"LGA Code", "Green %"}
    required_qgis = {"LGA Code", "Green %", "Valid pixels", "Green pixels"}
    missing_green = sorted(required_green - set(green.columns))
    missing_qgis = sorted(required_qgis - set(qgis.columns))
    if missing_green or missing_qgis:
        raise ValueError(
            f"Missing Green table columns={missing_green}; "
            f"missing QGIS columns={missing_qgis}"
        )

    boundary_codes = set(boundary["LOCAL_CODE"].astype(str))
    green_codes = set(green["LGA Code"].astype(str))
    qgis_codes = set(qgis["LGA Code"].astype(str))

    comparison = green[["LGA Code", "Green %"]].copy()
    comparison["LGA Code"] = comparison["LGA Code"].astype(str)
    qgis_compare = qgis[["LGA Code", "Green %", "Valid pixels", "Green pixels"]].copy()
    qgis_compare["LGA Code"] = qgis_compare["LGA Code"].astype(str)
    comparison = comparison.merge(
        qgis_compare,
        on="LGA Code",
        how="outer",
        suffixes=("_source", "_qgis"),
        indicator=True,
        validate="one_to_one",
    )
    comparison["green_pct_abs_diff"] = (
        comparison["Green %_source"] - comparison["Green %_qgis"]
    ).abs()
    comparison.to_csv(OUT_CSV, index=False)

    result = {
        "tool": "GeoPandas",
        "boundary_path": str(BOUNDARY),
        "green_table_path": str(GREEN_TABLE),
        "qgis_table_path": str(QGIS_TABLE),
        "boundary_crs": boundary.crs.to_string() if boundary.crs else None,
        "boundary_features": int(len(boundary)),
        "green_table_rows": int(len(green)),
        "qgis_table_rows": int(len(qgis)),
        "invalid_geometries": int((~boundary.geometry.is_valid).sum()),
        "empty_geometries": int(boundary.geometry.is_empty.sum()),
        "duplicate_boundary_codes": duplicate_values(boundary, "LOCAL_CODE"),
        "duplicate_green_codes": duplicate_values(green, "LGA Code"),
        "duplicate_qgis_codes": duplicate_values(qgis, "LGA Code"),
        "boundary_missing_green_codes": sorted(boundary_codes - green_codes),
        "green_missing_boundary_codes": sorted(green_codes - boundary_codes),
        "qgis_missing_boundary_codes": sorted(qgis_codes - boundary_codes),
        "green_missing_qgis_codes": sorted(green_codes - qgis_codes),
        "qgis_join_failures": int((comparison["_merge"] != "both").sum()),
        "max_green_pct_absolute_difference": float(
            comparison["green_pct_abs_diff"].dropna().max()
        ),
        "green_pct_within_1e-5": bool(
            comparison["green_pct_abs_diff"].dropna().le(1e-5).all()
        ),
        "status": "PASS",
    }

    failures = [
        result["invalid_geometries"] != 0,
        result["empty_geometries"] != 0,
        result["boundary_features"] != 132,
        result["green_table_rows"] != 132,
        result["qgis_table_rows"] != 132,
        bool(result["duplicate_boundary_codes"]),
        bool(result["duplicate_green_codes"]),
        bool(result["duplicate_qgis_codes"]),
        result["qgis_join_failures"] != 0,
        not result["green_pct_within_1e-5"],
    ]
    if any(failures):
        result["status"] = "FAIL"

    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"comparison_csv={OUT_CSV}")
    print(f"results_json={OUT_JSON}")
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
