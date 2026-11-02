# src

`run_aida2154_image_baseline.py` is the reproducible CPU-bounded image-analysis workflow. It processes one LGA crop at a time, calculates the GGC baseline, compares it with a second vegetation-index raster using LGA means, medians, and ranks, records disagreement cases, and writes aggregate outputs only. Run it from `courses/AIDA-2154/` with the approved QGIS Python environment, which supplies GDAL, Shapely, numpy, and pandas.

For a guided version with English explanations and displayed result tables, open `../AIDA2154_Image_Analysis.ipynb` in a Jupyter environment connected to the QGIS Python kernel.
