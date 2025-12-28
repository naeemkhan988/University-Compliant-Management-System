@echo off
REM MongoDB Setup Guide - Choose Your Option

cls
echo.
echo ====================================
echo MONGODB SETUP OPTIONS
echo ====================================
echo.

:menu
echo 1. Download MongoDB Community (Windows installer)
echo 2. Use MongoDB Atlas (Cloud - FREE)
echo 3. Create temporary test data without MongoDB
echo.
echo Select option (1-3):
set /p choice=

if "%choice%"=="1" goto option1
if "%choice%"=="2" goto option2
if "%choice%"=="3" goto option3
goto menu

:option1
echo.
echo ====================================
echo OPTION 1: Install MongoDB Locally
echo ====================================
echo.
echo 1. Download MongoDB Community from:
echo    https://www.mongodb.com/try/download/community
echo.
echo 2. Run the installer and follow the wizard
echo 3. MongoDB will install as Windows Service
echo 4. Once installed, restart this script
echo.
pause
goto end

:option2
echo.
echo ====================================
echo OPTION 2: MongoDB Atlas (Easiest)
echo ====================================
echo.
echo 1. Go to: https://www.mongodb.com/cloud/atlas
echo 2. Sign up for FREE account
echo 3. Create a cluster
echo 4. Get your connection string (looks like):
echo    mongodb+srv://username:password@cluster.mongodb.net/database
echo.
echo 5. Create .env file in this folder:
echo    MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/ucms_uop
echo.
echo 6. Then run: python app.py
echo.
pause
goto end

:option3
echo.
echo ====================================
echo OPTION 3: Test Mode (No MongoDB)
echo ====================================
echo.
echo Starting app in demo mode (limited functionality)...
echo.
cd /d "%~dp0"
timeout /t 3 /nobreak
python app.py
goto end

:end
echo.
pause
