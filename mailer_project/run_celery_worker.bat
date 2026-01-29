@echo off
REM Run Celery Worker for background tasks

echo ===================================
echo Django Mailer - Celery Worker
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

REM Check if Redis is running
echo.
echo Checking Redis connection...
python -c "import redis; redis.Redis(host='localhost', port=6379).ping()" >nul 2>&1
if errorlevel 1 (
    echo WARNING: Cannot connect to Redis!
    echo Make sure Redis is running on localhost:6379
    echo.
    echo For Windows, download Redis or use WSL2:
    echo https://github.com/microsoftarchive/redis/releases
    echo.
    echo Or install and run Redis via WSL2:
    echo wsl
    echo redis-server
    echo.
    echo Then run this script again.
    pause
    exit /b 1
)

echo.
echo Starting Celery worker...
echo.
echo Press Ctrl+C to stop the worker
echo.

celery -A mailer_project worker -l info

pause
