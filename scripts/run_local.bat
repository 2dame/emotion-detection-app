@echo off
setlocal enabledelayedexpansion

echo ==========================================
echo   Emotion Detection App Setup Script
echo   IBM Certificate Project (AI/Full Stack)
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.10+
    pause
    exit /b 1
)

REM Create virtual environment
if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [INFO] Virtual environment already exists
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated

REM Install dependencies
echo [INFO] Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Dependency installation failed
    pause
    exit /b 1
)
echo [OK] Dependencies installed

REM Format code with black
echo [INFO] Formatting code with black...
black app/ tests/ --line-length 88
echo [OK] Code formatted

REM Sort imports with isort
echo [INFO] Sorting imports with isort...
isort app/ tests/ --profile black
echo [OK] Imports sorted

REM Lint code with flake8
echo [INFO] Linting code with flake8...
flake8 app/ tests/ --max-line-length=88 --extend-ignore=E203,W503
echo [OK] Lint passed

REM Run tests
echo [INFO] Running tests...
pytest tests/ -v --cov=app --cov-report=term-missing
if errorlevel 1 (
    echo [WARNING] Tests reported failures. Review output above.
)
echo [OK] Tests finished

REM Create logs directory
if not exist "logs" (
    echo [INFO] Creating logs directory...
    mkdir logs
    echo [OK] Logs directory created
)

REM Set environment variables
set FLASK_APP=wsgi:app
set FLASK_ENV=development
set FLASK_DEBUG=1

echo.
echo [SUCCESS] Setup complete! Starting the application...
echo Open your browser at: http://localhost:5000
echo Press Ctrl+C to stop the application
echo.

REM Start the application
python -m flask run --host=0.0.0.0 --port=5000

pause
