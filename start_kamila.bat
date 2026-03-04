@echo off
echo ============================================
echo   KAMILA v2.0 - S.A.K.A. Core
echo ============================================
echo.

cd /d "%~dp0KamilaUnified\Brain"

REM Ativa ambiente virtual se existir
if exist "..\..\venv\Scripts\activate.bat" (
    call "..\..\venv\Scripts\activate.bat"
)

REM Inicia a Kamila
python kamila_v2.py

pause
