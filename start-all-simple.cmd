@echo off
REM Start both backend and frontend servers in separate windows

echo.
echo ========================================
echo Starting Full-Stack Authentication System
echo ========================================
echo.

REM Start backend in new window
echo Starting Backend (FastAPI) on port 8000...
start "Backend Server" cmd /k "cd /d C:\Users\sabas\Music\Alpha && .\.venv\Scripts\activate.bat && python main.py"

REM Wait for backend to start
timeout /t 3 /nobreak

REM Start frontend in new window
echo Starting Frontend (React) on port 3000...
start "Frontend Server" cmd /k "cd /d C:\Users\sabas\Music\Alpha\frontend && npm start"

echo.
echo ========================================
echo Both servers are starting...
echo ========================================
echo.
echo Frontend:  http://localhost:3000
echo Backend:   http://localhost:8000
echo API Docs:  http://localhost:8000/docs
echo.
echo Close each terminal window to stop the servers
echo ========================================
