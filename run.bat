@echo off
REM Deepfake Detection Application - Windows Launcher

echo.
echo ============================================================
echo  Zero-Shot Deepfake Detection Application
echo ============================================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Run the application
echo Starting application...
python run.py

pause
