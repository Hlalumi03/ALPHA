@echo off
cd /d "C:\Users\sabas\Music\Alpha"
call .\.venv\Scripts\activate.bat
echo Starting backend server on port 8000...
python main.py
pause
