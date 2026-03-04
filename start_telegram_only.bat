@echo off
echo ============================================
echo   KAMILA - Telegram Bot Only
echo ============================================
echo.

cd /d "%~dp0KamilaUnified\Brain"

REM Ativa ambiente virtual se existir
if exist "..\..\venv\Scripts\activate.bat" (
    call "..\..\venv\Scripts\activate.bat"
)

REM Verifica e instala dependências
echo Verificando dependencias...
python -c "import telegram" 2>NUL
if errorlevel 1 (
    echo Instalando python-telegram-bot...
    pip install python-telegram-bot
)

echo.
echo ============================================
echo   Iniciando Telegram Bot...
echo   Pressione Ctrl+C para parar
echo ============================================
echo.

REM Inicia apenas o Telegram
python -m modules.telegram_bot

pause
