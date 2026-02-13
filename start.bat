@echo off
REM AMD Battery Life Diagnostic Tool - Quick Start Script
REM This script sets up and launches the application

echo.
echo ========================================================
echo   AMD Battery Life Diagnostic Tool
echo   Version 2.9.0
echo ========================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.9 or later from python.org
    pause
    exit /b 1
)

echo [1/6] Checking Python version...
python -c "import sys; exit(0 if sys.version_info >= (3, 9) else 1)"
if %errorlevel% neq 0 (
    echo ERROR: Python 3.9 or later is required
    python --version
    pause
    exit /b 1
)
echo     Python version OK

REM Check if virtual environment exists
if not exist "venv" (
    echo [2/6] Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo     Virtual environment created
) else (
    echo [2/6] Virtual environment already exists
)

REM Activate virtual environment
echo [3/6] Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo     Virtual environment activated

REM Install/update core dependencies
echo [4/6] Installing core dependencies...
pip install --upgrade pip setuptools wheel --quiet
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo ERROR: Failed to install core dependencies
    echo Trying without --quiet flag...
    pip install -r requirements.txt
    pause
)
echo     Core dependencies installed

REM Install Windows-specific packages
echo [5/6] Installing Windows-specific packages...
echo     (This may take a moment...)
pip install pywin32 wmi comtypes --quiet
if %errorlevel% neq 0 (
    echo WARNING: Some Windows packages failed to install
    echo This is normal on non-Windows systems
    echo Trying alternative installation...
    pip install -r requirements-windows.txt
)
echo     Windows packages installed

REM Create necessary directories
if not exist "data" mkdir data
if not exist "reports" mkdir reports
if not exist "logs" mkdir logs
if not exist "temp" mkdir temp
if not exist "frontend" mkdir frontend

REM Copy frontend if not exists
if not exist "frontend\index.html" (
    echo     Setting up frontend...
    REM Frontend will be served from static files
)

REM Start the application
echo [6/6] Starting AMD Battery Life Diagnostic Tool...
echo.
echo ========================================================
echo   Application starting...
echo   
echo   Web Interface: http://localhost:5000
echo   
echo   Press Ctrl+C to stop the server
echo ========================================================
echo.

python app.py

REM Deactivate on exit
call venv\Scripts\deactivate.bat
