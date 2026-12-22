@echo off
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0"
where py >nul 2>nul && (set "PY=py -3") || (set "PY=python")
if not exist .venv\Scripts\python.exe (
    echo Installing packages, please wait...
    %PY% -m venv .venv
    .venv\Scripts\python -m pip install -q -r requirements.txt
)
.venv\Scripts\python -m pytest -v --cov=parking --cov-branch --cov-report=term-missing --cov-report=html
start "" htmlcov\index.html
pause
