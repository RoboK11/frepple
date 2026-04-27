@echo off
chcp 65001 >nul
cd /d "d:\src\frepple"

echo.
echo ========================================
echo   frePPLe Supply Chain Planning System
echo ========================================
echo.

echo [1/4] Entering project directory...
cd /d "d:\src\frepple"
if errorlevel 1 (
    echo      ERROR: Failed to enter project directory
    pause
    exit /b 1
)
echo      OK: Project directory: %cd%

echo.
echo [2/4] Activating virtual environment...
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    if errorlevel 1 (
        echo      ERROR: Failed to activate virtual environment
        pause
        exit /b 1
    )
    echo      OK: Virtual environment activated
) else (
    echo      ERROR: Virtual environment not found, please create it first
    echo             Run: python -m venv venv
    pause
    exit /b 1
)

echo.
echo [3/4] Configuring database connection...
set POSTGRES_HOST=shavwjli2101
set POSTGRES_PORT=5432
set POSTGRES_USER=postgres
set POSTGRES_PASSWORD=P@ssw0rd
set POSTGRES_DBNAME=frepple
echo      OK: Database host: %POSTGRES_HOST%
echo      OK: Database port: %POSTGRES_PORT%
echo      OK: Database user: %POSTGRES_USER%

echo.
echo [4/4] Starting development server...
echo.
echo ========================================
echo   Server is starting, please wait...
echo ========================================
echo.
echo   Access URL: http://localhost:8000
echo   Press Ctrl+C to stop the server
echo.

python frepplectl.py runserver 0.0.0.0:8000

echo.
echo ========================================
echo   Server stopped
echo ========================================
echo.
pause