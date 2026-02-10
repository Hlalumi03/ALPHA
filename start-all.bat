@echo off
REM Start both backend and frontend servers
REM Backend runs on 8000, Frontend on 3000

echo.
echo ============================================
echo Starting Full-Stack Authentication System
echo ============================================
echo.

REM Start backend in a new window
echo Starting Backend (FastAPI) on port 8000...
start cmd /k "cd /d C:\Users\sabas\Music\Alpha && .venv\Scripts\activate.bat && uvicorn main:app --reload --host 0.0.0.0 --port 8000"

REM Give backend time to start
timeout /t 3 /nobreak

REM Start frontend in a new window
echo Starting Frontend (React) on port 3000...
start cmd /k "cd /d C:\Users\sabas\Music\Alpha\frontend && npm start"

echo.
echo ============================================
echo Both servers are starting...
echo ============================================
echo.
echo Frontend:  http://localhost:3000
echo Backend:   http://localhost:8000
echo API Docs:  http://localhost:8000/docs
echo.
echo Press Ctrl+C in each terminal to stop the servers
echo.
pause
