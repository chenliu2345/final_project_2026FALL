# src

`run_aida2154_image_baseline.py` is the reproducible CPU-bounded image-analysis workflow. It processes one LGA crop at a time, calculates the GGC baseline, compares it with a second vegetation-index raster using LGA means, medians, and ranks, records disagreement cases, and writes aggregate outputs only. Run it from `courses/AIDA-2154/` with the approved QGIS Python environment, which supplies GDAL, Shapely, numpy, and pandas.

For a guided version with English explanations and displayed result tables, open `../AIDA2154_Image_Analysis.ipynb` in a standard Python/Jupyter environment after the GIS script and assertions have completed. The notebook is intentionally a portable results viewer: it reads the saved CSV outputs and does not import `osgeo`, so it does not require a QGIS-specific notebook kernel. If outputs need to be regenerated, run the script above and then `tests_or_assertions.py` first.
