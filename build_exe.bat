@echo off
REM ============================================================
REM  RollCall - build a standalone RollCall.exe (Windows)
REM  Result: dist\RollCall.exe  (share this with the HOD -
REM  it runs WITHOUT Python or VS Code installed)
REM ============================================================
cd /d "%~dp0"

call .venv\Scripts\activate.bat 2>nul
pip install pyinstaller --quiet

pyinstaller --noconfirm --onefile --windowed --name RollCall ^
    --collect-all customtkinter ^
    main.py

echo.
echo ============================================================
echo  Done! Your app is at:  dist\RollCall.exe
echo  On first launch it creates data\ and models\ next to itself
echo  (models auto-download once - needs internet that one time).
echo ============================================================
pause
