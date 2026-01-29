@echo off
REM Run Celery Beat for scheduled tasks

echo ===================================
echo Django Mailer - Celery Beat
echo ===================================
echo.

REM Activate virtual environment
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

echo.
echo Starting Celery Beat scheduler...
echo.
echo Press Ctrl+C to stop
echo.

celery -A mailer_project beat -l info

pause
