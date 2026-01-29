@echo off
REM Django Mailer Project Setup for Windows

echo ===================================
echo Django Mailer - Setup Script
echo ===================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo [1/5] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

echo.
echo [2/5] Upgrading pip...
python -m pip install --upgrade pip

echo.
echo [3/5] Installing dependencies...
pip install -r requirements.txt

echo.
echo [4/5] Running database migrations...
python manage.py makemigrations
python manage.py migrate

echo.
echo [5/5] Creating superuser (Django admin)...
python manage.py createsuperuser

echo.
echo ===================================
echo Setup Complete!
echo ===================================
echo.
echo Next steps:
echo 1. Make sure PostgreSQL is running (see run_postgresq.bat)
echo 2. Run the development server with: run_server.bat
echo 3. Access the application at: http://localhost:8000
echo.
pause
