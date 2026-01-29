@echo off
REM PostgreSQL Setup for Windows

echo ===================================
echo PostgreSQL Setup Guide for Windows
echo ===================================
echo.
echo This script provides setup instructions for PostgreSQL.
echo If PostgreSQL is not installed, download from:
echo https://www.postgresql.org/download/windows/
echo.
echo During installation:
echo 1. Leave default port: 5432
echo 2. Set password for postgres user (you'll need this)
echo 3. Allow PostgreSQL to start automatically
echo.
echo === Creating Database ===
echo.
echo Run these commands in PostgreSQL command line:
echo.
echo 1. Open PostgreSQL command prompt:
echo    - Press Windows+R
echo    - Type: psql -U postgres
echo    - Enter the password you set during installation
echo.
echo 2. Run these SQL commands:
echo.
echo    CREATE DATABASE mailer_db;
echo.
echo 3. Verify:
echo    \l
echo    (You should see mailer_db in the list)
echo.
echo 4. Exit:
echo    \q
echo.
echo === PostgreSQL Connection Details ===
echo Host: localhost
echo Port: 5432
echo Database: mailer_db
echo User: postgres
echo Password: postgres (or the one you set)
echo.
echo.
pause
