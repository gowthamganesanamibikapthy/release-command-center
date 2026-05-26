@echo off
REM Quick start script for Release Command Center (Windows)

setlocal enabledelayedexpansion

echo ================================
echo Release Command Center Setup
echo ================================
echo.

REM Backend setup
echo Setting up backend...
cd backend

if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

call venv\Scripts\activate.bat

echo Installing backend dependencies...
pip install -r requirements.txt -q

if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo [WARNING] Please edit backend\.env and add your GEMINI_API_KEY
)

cd ..

REM Frontend setup
echo.
echo Setting up frontend...
cd frontend

if not exist "node_modules" (
    echo Installing frontend dependencies...
    call npm install -q
)

if not exist ".env.local" (
    echo Creating .env.local file from template...
    copy .env.local.example .env.local
)

cd ..

echo.
echo ================================
echo [SUCCESS] Setup Complete!
echo ================================
echo.
echo To start the application:
echo.
echo Terminal 1 ^(Backend^):
echo   cd backend
echo   venv\Scripts\activate.bat
echo   python main.py
echo.
echo Terminal 2 ^(Frontend^):
echo   cd frontend
echo   npm run dev
echo.
echo Then open: http://localhost:3000
echo.
pause
