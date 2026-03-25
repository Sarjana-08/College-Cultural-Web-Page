@echo off
REM College Cultural Event Webpage - Quick Start Script for Windows
REM This script will set up and run the Streamlit app

echo ========================================
echo  College Cultural Event Webpage
echo  Quick Start Script (Windows)
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/4] Python found!
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo [2/4] Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
) else (
    echo [2/4] Virtual environment already exists!
)
echo.

REM Activate virtual environment
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo.

REM Install requirements
echo [4/4] Installing dependencies...
pip install -q -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo ========================================
echo ✓ Setup Complete!
echo ========================================
echo.
echo Starting Streamlit app...
echo.
echo The app will open in your default browser.
echo If it doesn't, navigate to: http://localhost:8501
echo.
echo Press Ctrl+C in terminal to stop the app
echo.

REM Run Streamlit
streamlit run app.py
pause
