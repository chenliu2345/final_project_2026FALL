@echo off
setlocal

REM AIDA final project - prepare the shared Python environment.
REM This script does not install QGIS. AIDA 2154 and AIDA 2362
REM require a local QGIS installation for GDAL/PyQGIS support.

cd /d "%~dp0"
echo.
echo ================================================
echo   AIDA Final Project - Environment Setup
echo ================================================
echo.

where py >nul 2>nul
if errorlevel 1 (
    echo ERROR: Python Launcher was not found.
    echo Install Python 3.12, then run this file again.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo [1/4] Creating the project virtual environment...
    py -3.12 -m venv .venv
    if errorlevel 1 goto :failed
) else (
    echo [1/4] Existing .venv found; keeping it.
)

echo [2/4] Upgrading pip...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :failed

echo [3/4] Installing project requirements...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :failed

echo [4/4] Registering the VS Code notebook kernel...
".venv\Scripts\python.exe" -m ipykernel install --user --name aida-final-project --display-name "Python (.venv) - AIDA Final Project"
if errorlevel 1 goto :failed

echo.
echo Setup complete.
echo.
echo Use this kernel for AIDA 2156:
echo   Python (.venv) - AIDA Final Project
echo.
echo AIDA 2154 requires a Python environment that satisfies courses\AIDA-2154\requirements.txt
echo   and provides GDAL, Shapely, numpy, and pandas. Select that environment for the notebook.
echo.
echo AIDA 2362 is opened in QGIS using the .qgz project file.
echo.
pause
exit /b 0

:failed
echo.
echo Setup failed. Check the error above, then run setup.bat again.
pause
exit /b 1
