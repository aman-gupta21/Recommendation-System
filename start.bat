@echo off
REM Startup script for Windows

echo Starting E-Commerce Recommendation System...
echo.

echo [1/4] Checking Python...
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo √ Python found
echo.

echo [2/4] Checking Node.js...
where node >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Node.js not found. Please install Node.js 14+
    pause
    exit /b 1
)
echo √ Node.js found
echo.

echo [3/4] Starting Backend...
cd backend
pip install -q -r requirements.txt
start "Backend" python app.py
echo √ Backend started on http://localhost:5000
timeout /t 3 /nobreak
echo.

echo [4/4] Starting Frontend...
cd ..\frontend
call npm install --quiet
start "Frontend" npm start
echo √ Frontend started on http://localhost:3000
echo.

echo System is running!
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Press Ctrl+C in the terminal windows to stop the servers
pause
