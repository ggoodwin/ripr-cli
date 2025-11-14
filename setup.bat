@echo off
REM Setup script for Media Downloader development environment (Windows)

echo ===================================
echo Media Downloader Setup
echo ===================================
echo.

REM Check Python version
echo Checking Python version...
python --version

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements-dev.txt

REM Install package in development mode
echo.
echo Installing package in development mode...
pip install -e .

echo.
echo ===================================
echo Setup complete!
echo ===================================
echo.
echo To activate the virtual environment, run:
echo   venv\Scripts\activate.bat
echo.
echo To run the CLI:
echo   ripr --help
echo.
echo To run tests:
echo   pytest
echo.
pause
