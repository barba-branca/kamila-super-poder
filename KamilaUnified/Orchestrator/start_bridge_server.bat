@echo off
echo ============================================
echo   KAMILA BRIDGE SERVER - Agent S
echo ============================================
echo.

REM Vai para o diretório do script
cd /d "%~dp0"

REM Ativa o ambiente virtual se existir
if exist "..\..\venv\Scripts\activate.bat" (
    call "..\..\venv\Scripts\activate.bat"
    echo [OK] Ambiente virtual ativado
) else (
    echo [AVISO] Ambiente virtual nao encontrado, usando Python do sistema
)

REM Verifica e instala dependências necessárias
echo.
echo [1/4] Verificando Flask...
python -c "import flask" 2>NUL
if errorlevel 1 (
    echo     Instalando Flask...
    pip install flask
) else (
    echo     OK
)

echo [2/4] Verificando pyautogui (para Agent S)...
python -c "import pyautogui" 2>NUL
if errorlevel 1 (
    echo     Instalando pyautogui...
    pip install pyautogui
) else (
    echo     OK
)

echo [3/4] Verificando requests...
python -c "import requests" 2>NUL
if errorlevel 1 (
    echo     Instalando requests...
    pip install requests
) else (
    echo     OK
)

echo [4/4] Verificando python-dotenv...
python -c "import dotenv" 2>NUL
if errorlevel 1 (
    echo     Instalando python-dotenv...
    pip install python-dotenv
) else (
    echo     OK
)

echo.
echo ============================================
echo   Bridge Server iniciando na porta 5001
echo   Pressione Ctrl+C para parar
echo ============================================
echo.

REM Inicia o servidor
python bridge_server.py

pause
