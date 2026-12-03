"""AIDA 2154 LGA-level greenness image baseline and validation.

This version uses GDAL and Shapely, both included with the local QGIS
installation. It processes one LGA crop at a time and writes aggregate results.
"""

from pathlib import Path
import json
import time

import numpy as np
import pandas as pd
from osgeo import gdal, osr
from shapely.geometry import shape
from shapely.ops import transform as shapely_transform
from shapely import contains_xy

gdal.UseExceptions()

COURSE = Path(__file__).resolve().parents[1]
PROJECT = COURSE.parents[1]
BOUNDARY = PROJECT / "shared-resources" / "data" / "raw" / "alberta_lga_official.geojson"
GGC = PROJECT / "shared-resources" / "data" / "raw" / "ggc_cvg_2023.tif"
NDVI = PROJECT / "shared-resources" / "andvi_mivdn_2023" / "andvi_mivdn_2023.tif"
GREEN_SOURCE = PROJECT / "shared-resources" / "data" / "raw" / "lga_green_percentage_2023.csv"
OUTPUT = COURSE / "outputs"
OUTPUT.mkdir(exist_ok=True)


def load_features():
    source = json.loads(BOUNDARY.read_text(encoding="utf-8"))
    features = source["features"]
    codes = [f["properties"].get("LOCAL_CODE") for f in features]
    if len(features) != 132 or len(set(codes)) != 132:
        raise AssertionError("Expected 132 official LGA features with unique LOCAL_CODE values")
    return features


def make_transform(source_wkt):
    source = osr.SpatialReference()
    source.ImportFromEPSG(4326)
    target = osr.SpatialReference()
    target.ImportFromWkt(source_wkt)
    source.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    target.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    coordinate_transform = osr.CoordinateTransformation(source, target)

    def project(x, y, z=None):
        if np.isscalar(x):
            point = coordinate_transform.TransformPoint(float(x), float(y))
            return point[0], point[1]
        points = [coordinate_transform.TransformPoint(float(a), float(b)) for a, b in zip(x, y)]
        return np.array([p[0] for p in points]), np.array([p[1] for p in points])

    return project


def read_polygon_window(dataset, polygon):
    gt = dataset.GetGeoTransform()
    inverse = gdal.InvGeoTransform(gt)
    minx, miny, maxx, maxy = polygon.bounds
    corners = [(minx, miny), (minx, maxy), (maxx, miny), (maxx, maxy)]
    pixels = [gdal.ApplyGeoTransform(inverse, x, y) for x, y in corners]
    xoff = max(0, int(np.floor(min(p[0] for p in pixels))))
    yoff = max(0, int(np.floor(min(p[1] for p in pixels))))
    xend = min(dataset.RasterXSize, int(np.ceil(max(p[0] for p in pixels))) + 1)
    yend = min(dataset.RasterYSize, int(np.ceil(max(p[1] for p in pixels))) + 1)
    if xend <= xoff or yend <= yoff:
        raise AssertionError("Polygon does not overlap raster")
    array = dataset.ReadAsArray(xoff, yoff, xend - xoff, yend - yoff)
    rows, cols = np.indices(array.shape)
    pixel_x = cols + xoff + 0.5
    pixel_y = rows + yoff + 0.5
    xs = gt[0] + pixel_x * gt[1] + pixel_y * gt[2]
    ys = gt[3] + pixel_x * gt[4] + pixel_y * gt[5]
    inside = contains_xy(polygon, xs, ys)
    return array, inside


def zonal_percentages(features, ggc_ds, index_ds):
    ggc_project = make_transform(ggc_ds.GetProjectionRef())
    index_project = make_transform(index_ds.GetProjectionRef())
    ggc_band = ggc_ds.GetRasterBand(1)
    ggc_nodata = ggc_band.GetNoDataValue()
    if ggc_nodata is None:
        raise AssertionError("GGC raster must declare a NoData value before validation")
    rows = []
    for feature in features:
        props = feature["properties"]
        polygon = shape(feature["geometry"])
        ggc_polygon = shapely_transform(ggc_project, polygon)
        index_polygon = shapely_transform(index_project, polygon)
        ggc_array, ggc_inside = read_polygon_window(ggc_ds, ggc_polygon)
        index_array, index_inside = read_polygon_window(index_ds, index_polygon)
        ggc_valid = ggc_inside & np.isfinite(ggc_array) & (ggc_array != ggc_nodata)
        index_valid = index_inside & np.isfinite(index_array) & (index_array > -1e20)
        if not ggc_valid.any() or not index_valid.any():
            raise AssertionError(f"No valid pixels for {props['LOCAL_CODE']}")
        ggc_green = ggc_valid & (ggc_array == 2)
        rows.append({
            "LGA Code": props["LOCAL_CODE"],
            "LGA Name": props.get("LOCAL_NAME"),
            "URBAN": props.get("URBAN"),
            "GGC valid pixels": int(ggc_valid.sum()),
            "GGC green pixels": int(ggc_green.sum()),
            "GGC Green %": 100.0 * ggc_green.sum() / ggc_valid.sum(),
            "Index valid pixels": int(index_valid.sum()),
            "Index mean": float(index_array[index_valid].mean()),
            "Index median": float(np.median(index_array[index_valid])),
        })
    return pd.DataFrame(rows).sort_values("LGA Code").reset_index(drop=True)


def main():
    started = time.perf_counter()
    features = load_features()
    ggc_ds, index_ds = gdal.Open(str(GGC)), gdal.Open(str(NDVI))
    if ggc_ds.GetProjectionRef() != index_ds.GetProjectionRef():
        raise AssertionError("GGC and NDVI rasters do not use the same CRS")
    if (ggc_ds.RasterXSize, ggc_ds.RasterYSize) != (index_ds.RasterXSize, index_ds.RasterYSize):
        raise AssertionError("GGC and NDVI rasters do not use the same dimensions")
    ggc_nodata = ggc_ds.GetRasterBand(1).GetNoDataValue()
    results = zonal_percentages(features, ggc_ds, index_ds)
    ggc_ds, index_ds = None, None

    source = pd.read_csv(GREEN_SOURCE, encoding="utf-8-sig")[["LGA Code", "Green %"]].rename(columns={"Green %": "Existing Green %"})
    results = results.merge(source, on="LGA Code", how="left", validate="one_to_one")
    if results["Existing Green %"].isna().any():
        raise AssertionError("Existing green table did not match all LGA codes")
    results["Baseline difference"] = results["GGC Green %"] - results["Existing Green %"]
    results["Absolute difference"] = results["Baseline difference"].abs()
    results["GGC rank"] = results["GGC Green %"].rank(method="average", pct=True)
    results["Index mean rank"] = results["Index mean"].rank(method="average", pct=True)
    results["Absolute rank difference"] = (results["GGC rank"] - results["Index mean rank"]).abs()
    results.round(6).to_csv(OUTPUT / "lga_green_image_validation.csv", index=False)

    metrics = []
    metrics.append({"Comparison": "GGC vs existing table", "N LGAs": len(results), "Mean difference": results["Baseline difference"].mean(), "Median difference": results["Baseline difference"].median(), "MAE": results["Baseline difference"].abs().mean(), "Max absolute difference": results["Baseline difference"].abs().max()})
    metrics.append({"Comparison": "GGC rank vs index-mean rank", "N LGAs": len(results), "Mean difference": results["GGC rank"].mean() - results["Index mean rank"].mean(), "Median difference": results["GGC rank"].median() - results["Index mean rank"].median(), "MAE": results["Absolute rank difference"].mean(), "Max absolute difference": results["Absolute rank difference"].max()})
    pd.DataFrame(metrics).round(6).to_csv(OUTPUT / "image_validation_metrics.csv", index=False)
    results.nlargest(10, "Absolute rank difference").to_csv(OUTPUT / "representative_failure_cases.csv", index=False)
    group = results.assign(**{"Urban group": np.where(results["URBAN"].isin(["METRO", "URBAN"]), "URBAN-DOMINANT", "NON-URBAN-DOMINANT")})
    group.groupby("Urban group")[["GGC Green %", "Index mean", "Index median", "Absolute rank difference"]].agg(["count", "mean", "median", "max"]).round(6).to_csv(OUTPUT / "image_validation_by_urban_group.csv")

    elapsed = time.perf_counter() - started
    run_log = ["# AIDA 2154 image-analysis run log", "", f"- LGA features processed: {len(results)}", f"- GGC raster: {GGC.relative_to(PROJECT).as_posix()}", f"- Vegetation-index raster: {NDVI.relative_to(PROJECT).as_posix()}", "- Baseline class: GGC raster value 2", f"- GGC NoData: value {ggc_nodata} excluded from valid-pixel denominators", "- Index NoData: values <= -1e20 excluded", "- Validation: LGA index mean/median and rank agreement; no unverified NDVI threshold was used", f"- Runtime seconds: {elapsed:.2f}", "- Validation status: outputs generated; inspect failure cases and source permissions before release."]
    (OUTPUT / "clean-run-log.md").write_text("\n".join(run_log) + "\n", encoding="utf-8")
    print(f"processed={len(results)}")
    print(f"runtime_seconds={elapsed:.2f}")


if __name__ == "__main__":
    main()
