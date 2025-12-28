@echo off
REM Quick Start Script for UCMS Project

echo.
echo ====================================
echo University Complaint Management System
echo ====================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing/updating dependencies...
pip install -r requirements.txt -q

echo.
echo ====================================
echo IMPORTANT: Start MongoDB First!
echo ====================================
echo.
echo Option 1: If MongoDB is installed on Windows:
echo   - Open Services and start MongoDB
echo   - Or run: mongod
echo.
echo Option 2: Use Docker:
echo   - docker run -d -p 27017:27017 --name mongodb mongo:latest
echo.
echo Option 3: Use MongoDB Atlas (Cloud):
echo   - Create .env file with your MONGO_URI
echo.
echo Press any key when MongoDB is ready...
pause

echo Starting application...
python app.py

pause
