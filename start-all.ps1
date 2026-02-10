#!/usr/bin/env pwsh
# Start both backend and frontend servers

Write-Host "Starting Full-Stack Authentication System..." -ForegroundColor Green
Write-Host ""

# Activate virtual environment and start backend
Write-Host "Starting Backend (FastAPI) on port 8000..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit -Command `"cd 'C:\Users\sabas\Music\Alpha'; & '.\\.venv\\Scripts\\Activate.ps1'; uvicorn main:app --reload --host 0.0.0.0 --port 8000`""

# Give backend time to start
Start-Sleep -Seconds 3

# Start frontend
Write-Host "Starting Frontend (React) on port 3000..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit -Command `"cd 'C:\Users\sabas\Music\Alpha\frontend'; npm start`""

Write-Host ""
Write-Host "Both servers are starting..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Frontend:  http://localhost:3000" -ForegroundColor Green
Write-Host "Backend:   http://localhost:8000" -ForegroundColor Green
Write-Host "API Docs:  http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C in each terminal to stop the servers" -ForegroundColor Yellow
