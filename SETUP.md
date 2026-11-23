# Final Project Setup Guide

This project is designed for Windows and contains three separate course contributions:

- **AIDA 2154 — COMPUTER VISION**: uses geospatial imagery and requires the QGIS Python libraries for GDAL/PROJ/Shapely support.
- **AIDA 2156 — EDA**: uses the root Python virtual environment.
- **AIDA 2362 — GIS**: uses QGIS to open and run the portable `.qgz` project. A small optional validation layer uses GeoPandas; PostGIS validation requires a separate PostgreSQL/PostGIS installation.

## 1. One-click setup for the shared Python environment

From the repository root, double-click:

```text
setup.bat
```

The script creates `.venv`, installs the root `requirements.txt`, and registers this VS Code notebook kernel:

```text
Python (.venv) - AIDA Final Project
```

The script requires Python 3.12. If the package download is blocked, run it again when the computer has internet access.

## 2. Manual setup from PowerShell

If the batch file cannot be used, run:

```powershell
cd <repository-root>
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --user --name aida-final-project --display-name "Python (.venv) - AIDA Final Project"
```

PowerShell activation is optional. Directly calling `.venv\Scripts\python.exe` avoids execution-policy problems.

## 3. Select the VS Code Notebook kernel

Open a notebook and click **Select Kernel** in the upper-right corner.

Use:

```text
Python (.venv) - AIDA Final Project
```

for AIDA 2156. Do not use this kernel for the full AIDA 2154 image workflow because it does not provide GDAL/PROJ.

## 4. Run AIDA 2154 COMPUTER VISION

Select this interpreter for the 2154 notebook:

```text
C:\Program Files\QGIS 3.44.14\apps\Python312\python.exe
```

The first setup cell in `courses/AIDA-2154/AIDA2154_Image_Analysis.ipynb` sets the QGIS data paths:

```python
import os

os.environ["PROJ_LIB"] = r"C:\Program Files\QGIS 3.44.14\share\proj"
os.environ["GDAL_DATA"] = r"C:\Program Files\QGIS 3.44.14\apps\gdal\share\gdal"
```

After selecting the QGIS kernel, restart the kernel and run the notebook from the first cell. These paths prevent PostgreSQL/PostGIS from supplying an incompatible `proj.db`.

## 5. Run AIDA 2156 EDA

Open:

```text
courses/AIDA-2156/AIDA2156_EDA.ipynb
```

Select `Python (.venv) - AIDA Final Project`, restart the kernel, and run the notebook from the first cell.

## 6. Run AIDA 2362 GIS

Open this project in QGIS:

```text
courses/AIDA-2362/Alberta_LGA_Greenness.qgz
```

The QGIS project uses relative paths. Keep the repository folder structure unchanged when moving or extracting the project.

### 6.1 Run the GeoPandas validation

The QGIS project remains the primary GIS workflow. GeoPandas is used only to
independently check geometry validity, CRS, LGA identifiers, joins, row counts,
and Green-% consistency with the final QGIS CSV.

From the repository root, install the validation dependencies and run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r courses\AIDA-2362\validation\requirements.txt
.\.venv\Scripts\python.exe courses\AIDA-2362\validation\geopandas_validation.py
```

The script writes its JSON summary and comparison CSV to
`courses/AIDA-2362/validation/`.

### 6.2 Run the PostGIS validation

PostGIS is not required to open the QGIS project. If PostgreSQL/PostGIS and
GDAL/OGR are installed, follow the import commands and `psql` command at the
top of `courses/AIDA-2362/validation/postgis_validation.sql`. The SQL checks
feature counts, geometry validity, SRID, duplicate IDs, and unmatched IDs. It
does not replace QGIS raster zonal statistics.

## 7. Open the HTML showcase

Open:

```text
web/index.html
```

The HTML showcase does not require Python or Streamlit. It presents the results from all three courses and links to the original evidence packages.

## Environment summary

| Work | Environment |
|---|---|
| AIDA 2154 notebook | QGIS 3.44.14 Python |
| AIDA 2156 notebook | Root `.venv` |
| AIDA 2362 project | QGIS desktop |
| AIDA 2362 GeoPandas check | Root `.venv` plus `courses/AIDA-2362/validation/requirements.txt` |
| AIDA 2362 PostGIS check | PostgreSQL/PostGIS plus GDAL/OGR, optional |
| HTML showcase | Browser |
