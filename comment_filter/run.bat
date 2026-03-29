@echo off
REM AI Comment Filter - Windows Startup Script

echo =================================
echo AI-Powered Comment Filter Setup
echo =================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install --upgrade pip >nul 2>&1
pip install -r backend\requirements.txt

REM Train model
echo Training model...
python train_model.py

REM Start Flask app
echo.
echo =================================
echo Starting Flask server...
echo =================================
echo Access the app at: http://localhost:5000
echo Admin panel at: http://localhost:5000/admin
echo.

cd backend
python app.py

pause
