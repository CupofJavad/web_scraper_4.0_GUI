@echo off
REM Web Scrape GUI 4.0 - Application Launcher
REM This script launches the GUI application

setlocal enabledelayedexpansion

REM Check if virtual environment exists
if not exist venv (
    echo.
    echo ERROR: Virtual environment not found.
    echo Please run setup.bat first to set up the application.
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment and run the GUI
call venv\Scripts\activate.bat
python extractcombine_gui.py
