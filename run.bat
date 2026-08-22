@echo off
echo =========================================
echo Starting EduVerse Application
echo =========================================

:: Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found in 'venv' directory.
    echo Please ensure the venv is set up correctly.
    pause
    exit /b
)

:: Activate the virtual environment
echo [1/3] Activating virtual environment...
call venv\Scripts\activate.bat

:: Wait a moment to ensure activation
timeout /t 1 /nobreak > NUL

:: Open the browser to localhost
echo [2/3] Opening your default web browser to http://localhost:8000...
start http://localhost:8000

:: Start the FastAPI server
echo [3/3] Starting the FastAPI server...
echo Press Ctrl+C to stop the server at any time.
echo -----------------------------------------
uvicorn backend.main:app --reload
