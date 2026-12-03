"""Recalculate AIDA 2362 Green % under a changed raster-class definition."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from osgeo import gdal, osr
from shapely.geometry import shape
from shapely.ops import transform as project_geometry
from shapely import contains_xy

ROOT = Path(__file__).resolve().parents[4]
BOUNDARY = ROOT / "shared-resources/data/raw/alberta_lga_official.geojson"
RASTER = ROOT / "shared-resources/data/raw/ggc_cvg_2023.tif"
OUT = ROOT / "courses/AIDA-2362/outputs/sensitivity-check.csv"

def transform_for(wkt):
    source, target = osr.SpatialReference(), osr.SpatialReference()
    source.ImportFromEPSG(4326); target.ImportFromWkt(wkt)
    source.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    target.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    ct = osr.CoordinateTransformation(source, target)
    return lambda x, y, z=None: (ct.TransformPoint(float(x), float(y))[0], ct.TransformPoint(float(x), float(y))[1])

def pixel_values(ds, polygon):
    gt = ds.GetGeoTransform(); inv = gdal.InvGeoTransform(gt)
    minx, miny, maxx, maxy = polygon.bounds
    pix = [gdal.ApplyGeoTransform(inv, x, y) for x, y in ((minx,miny),(minx,maxy),(maxx,miny),(maxx,maxy))]
    x0, y0 = max(0, int(np.floor(min(p[0] for p in pix)))), max(0, int(np.floor(min(p[1] for p in pix))))
    x1, y1 = min(ds.RasterXSize, int(np.ceil(max(p[0] for p in pix))) + 1), min(ds.RasterYSize, int(np.ceil(max(p[1] for p in pix))) + 1)
    a = ds.ReadAsArray(x0, y0, x1-x0, y1-y0); rows, cols = np.indices(a.shape)
    px, py = cols+x0+0.5, rows+y0+0.5
    xs, ys = gt[0]+px*gt[1]+py*gt[2], gt[3]+px*gt[4]+py*gt[5]
    return a[contains_xy(polygon, xs, ys)]

features = json.loads(BOUNDARY.read_text(encoding="utf-8"))["features"]
ds = gdal.Open(str(RASTER)); project = transform_for(ds.GetProjectionRef())
nodata = ds.GetRasterBand(1).GetNoDataValue()
rows = []
for feature in features:
    values = pixel_values(ds, project_geometry(project, shape(feature["geometry"])))
    values = values[np.isfinite(values) & (values != nodata)]
    baseline = int((values == 2).sum()); changed = int(np.isin(values, [1, 2]).sum())
    rows.append({"LGA Code": feature["properties"]["LOCAL_CODE"], "LGA Name": feature["properties"].get("LOCAL_NAME"), "Valid pixels": int(values.size), "Baseline green pixels (class 2)": baseline, "Baseline Green %": 100*baseline/values.size, "Changed green pixels (classes 1 or 2)": changed, "Changed Green %": 100*changed/values.size, "Absolute difference (pp)": 100*(changed-baseline)/values.size})
result = pd.DataFrame(rows).sort_values("LGA Code")
result["Changed ID"] = result["Absolute difference (pp)"].ne(0)
result.to_csv(OUT, index=False)
print(f"sensitivity_rows={len(result)} changed_ids={int(result['Changed ID'].sum())}")
