@echo off
REM Mental Health Assistant - Startup Script for Windows

echo ====================================
echo Mental Health Assistant - Startup
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

REM Create .env if it doesn't exist
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env >nul
)

REM Initialize sample data
echo Initializing database with sample data...
python init_sample_data.py
if errorlevel 1 (
    echo Warning: Failed to initialize sample data
)

echo.
echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To start the application:
echo.
echo Terminal 1 (Backend API):
echo   python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
echo.
echo Terminal 2 (Frontend):
echo   streamlit run frontend/app.py
echo.
echo Then open your browser and go to:
echo   http://localhost:8501
echo.
echo Test Credentials:
echo   Patient: patient1 / password123
echo   Doctor: doctor1 / password123
echo.
pause
