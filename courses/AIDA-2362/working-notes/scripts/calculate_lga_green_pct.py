import csv
import json
from pathlib import Path

import rasterio
from rasterio.mask import mask
from rasterio.warp import transform_geom


ROOT = Path(__file__).resolve().parents[1]
BOUNDARY = ROOT / "alberta_lga_official.geojson"
RASTER = ROOT / "Greengrey classification for southern Canada 2023" / "ggc_cvg_2023.tif"
OUT_CSV = ROOT / "lga_green_percentage_2023.csv"
OUT_GEOJSON = ROOT / "alberta_lga_green_2023.geojson"


def main():
    source = json.loads(BOUNDARY.read_text(encoding="utf-8"))
    features = source["features"]
    rows = []
    enriched = []

    with rasterio.open(RASTER) as src:
        for feature in features:
            props = dict(feature.get("properties") or {})
            geom = transform_geom("EPSG:4326", src.crs, feature["geometry"])
            data, _ = mask(src, [geom], crop=True, filled=False)
            band = data[0]
            valid = ~band.mask
            valid_count = int(valid.sum())
            green_count = int(((band.data == 2) & valid).sum())
            green_pct = (green_count / valid_count * 100.0) if valid_count else None

            props.update(
                {
                    "green_px": green_count,
                    "valid_px": valid_count,
                    "green_pct": round(green_pct, 6) if green_pct is not None else None,
                }
            )
            rows.append(
                {
                    "LGA Code": props.get("LOCAL_CODE"),
                    "LGA Name": props.get("LOCAL_NAME"),
                    "URBAN": props.get("URBAN"),
                    "Green pixels": green_count,
                    "Valid pixels": valid_count,
                    "Green %": round(green_pct, 6) if green_pct is not None else None,
                }
            )
            enriched.append(
                {
                    "type": "Feature",
                    "geometry": feature["geometry"],
                    "properties": props,
                }
            )

    rows.sort(key=lambda row: row["LGA Code"] or "")
    with OUT_CSV.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    output_geojson = {
        "type": "FeatureCollection",
        "name": "alberta_lga_green_2023",
        "features": enriched,
    }
    OUT_GEOJSON.write_text(json.dumps(output_geojson, ensure_ascii=False), encoding="utf-8")

    values = [row["Green %"] for row in rows if row["Green %"] is not None]
    print(f"features={len(rows)}")
    print(f"missing_green_pct={len(rows) - len(values)}")
    print(f"min_green_pct={min(values):.6f}")
    print(f"max_green_pct={max(values):.6f}")
    print(f"mean_green_pct={sum(values) / len(values):.6f}")
    print(f"csv={OUT_CSV}")
    print(f"geojson={OUT_GEOJSON}")


if __name__ == "__main__":
    main()
