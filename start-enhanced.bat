@echo off
REM AMD Battery Life Diagnostic Tool - Enhanced Quick Start
REM Handles installation issues gracefully

setlocal EnableDelayedExpansion

echo.
echo ============================================================
echo   AMD Battery Life Diagnostic Tool v2.9.0
echo   Quick Start Installer
echo ============================================================
echo.

REM Check Python
echo [Step 1/7] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Python is not installed or not in PATH
    echo.
    echo Please install Python 3.9 or later from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYVER=%%i
echo     Found Python %PYVER%

REM Check version
python -c "import sys; exit(0 if sys.version_info >= (3, 9) else 1)" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Python 3.9 or later is required
    echo     Current version: %PYVER%
    echo.
    pause
    exit /b 1
)
echo     Version OK

REM Create virtual environment
echo.
echo [Step 2/7] Setting up virtual environment...
if not exist "venv" (
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo     Created new virtual environment
) else (
    echo     Using existing virtual environment
)

REM Activate virtual environment
echo.
echo [Step 3/7] Activating virtual environment...
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo     Activated
) else (
    echo [ERROR] Virtual environment activation script not found
    pause
    exit /b 1
)

REM Upgrade pip
echo.
echo [Step 4/7] Upgrading pip...
python -m pip install --upgrade pip setuptools wheel --quiet >nul 2>&1
if %errorlevel% neq 0 (
    echo     Warning: pip upgrade failed, continuing...
) else (
    echo     pip upgraded
)

REM Install core dependencies
echo.
echo [Step 5/7] Installing core dependencies...
echo     This may take a few minutes...
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo.
    echo [WARNING] Some packages failed to install
    echo Trying without --quiet flag...
    echo.
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo [ERROR] Core installation failed
        echo.
        echo Troubleshooting:
        echo 1. Check your internet connection
        echo 2. See INSTALLATION.md for detailed help
        echo 3. Try: pip install --upgrade pip
        echo.
        pause
        exit /b 1
    )
)
echo     Core packages installed

REM Install Windows packages
echo.
echo [Step 6/7] Installing Windows-specific packages...
echo     (Optional - tool works with reduced functionality if these fail)

REM Try to install Windows packages
pip install pywin32 >nul 2>&1
if %errorlevel% equ 0 (
    echo     - pywin32: OK
    set WIN32_OK=1
) else (
    echo     - pywin32: FAILED ^(optional^)
    set WIN32_OK=0
)

pip install wmi >nul 2>&1
if %errorlevel% equ 0 (
    echo     - wmi: OK
    set WMI_OK=1
) else (
    echo     - wmi: FAILED ^(optional^)
    set WMI_OK=0
)

pip install comtypes >nul 2>&1
if %errorlevel% equ 0 (
    echo     - comtypes: OK
) else (
    echo     - comtypes: FAILED ^(optional^)
)

REM Create directories
echo.
echo [Step 7/7] Setting up directories...
if not exist "data" mkdir data >nul 2>&1
if not exist "reports" mkdir reports >nul 2>&1
if not exist "logs" mkdir logs >nul 2>&1
if not exist "temp" mkdir temp >nul 2>&1
if not exist "frontend" mkdir frontend >nul 2>&1
echo     Directories created

REM Installation summary
echo.
echo ============================================================
echo   Installation Summary
echo ============================================================
echo   Python: %PYVER%
echo   Core packages: OK
if !WIN32_OK! equ 1 (
    echo   Windows packages: OK ^(Full functionality^)
) else (
    echo   Windows packages: Limited ^(Reduced functionality^)
    echo   
    echo   Note: Tool will work but some features may be limited
    echo   To install Windows packages later, run:
    echo   pip install pywin32 wmi comtypes
)
echo ============================================================
echo.

REM Start application
echo Starting AMD Battery Life Diagnostic Tool...
echo.
echo ============================================================
echo   Server starting on http://localhost:5000
echo   
echo   The application will open in your browser
echo   
echo   Press Ctrl+C to stop the server
echo ============================================================
echo.

REM Try to open browser
timeout /t 2 /nobreak >nul
start http://localhost:5000

REM Run the application
python app.py

REM Cleanup on exit
echo.
echo Server stopped.
call venv\Scripts\deactivate.bat >nul 2>&1
pause
