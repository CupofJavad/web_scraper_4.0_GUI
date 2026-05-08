@echo off
REM Web Scrape GUI 4.0 - Windows Setup Script
REM This script sets up the virtual environment and installs dependencies

setlocal enabledelayedexpansion

echo.
echo ====================================
echo Web Scrape GUI 4.0 - Setup Script
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.8 or higher from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo.

REM Create virtual environment
if exist venv (
    echo [OK] Virtual environment already exists
) else (
    echo [SETUP] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
)

echo.
echo [SETUP] Activating virtual environment...
call venv\Scripts\activate.bat

echo [SETUP] Installing dependencies...
pip install -r requirements_gui.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To run the application, use:
echo   - Double-click: run.bat
echo   - Or manually: venv\Scripts\python.exe extractcombine_gui.py
echo.
pause
