@echo off
REM Run Django Development Server

echo ===================================
echo Django Mailer - Development Server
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

REM Check if PostgreSQL is running
echo.
echo Checking PostgreSQL connection...
python -c "import psycopg2; psycopg2.connect(dbname='mailer_db', user='postgres', password='postgres', host='localhost')" >nul 2>&1
if errorlevel 1 (
    echo WARNING: Cannot connect to PostgreSQL!
    echo Make sure PostgreSQL is running and mailer_db database is created.
    echo.
    echo Database setup instructions:
    echo Run: setup_postgresql.bat
    echo.
    pause
)

echo.
echo Starting Django development server...
echo.
echo Access the application at: http://localhost:8000
echo Admin panel at: http://localhost:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver

pause
