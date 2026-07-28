@echo off
REM ============================================================
REM  RollCall - one-click run (Windows)
REM  Creates a virtual env on first run, installs dependencies,
REM  then launches the app.
REM ============================================================
cd /d "%~dp0"

if not exist ".venv" (
    echo [RollCall] First run: creating virtual environment...
    python -m venv .venv || goto :nopython
)

call .venv\Scripts\activate.bat
echo [RollCall] Checking dependencies...
pip install -r requirements.txt --quiet

echo [RollCall] Starting app...
python main.py
pause
exit /b

:nopython
echo.
echo Python was not found. Install Python 3.10+ from https://python.org
echo and tick "Add python.exe to PATH" during installation.
pause
