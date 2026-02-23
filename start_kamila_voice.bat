@echo off
echo ===================================================
echo   KAMILA V2.0 - S.A.K.A. CORE
echo   (Voice: Lily | Brain: Gemini | Hands: Agent S)
echo ===================================================

:: Start Bridge Server in BACKGROUND (Minimizado) for Agent S
start /min "Kamila Bridge (Agent S)" cmd /k "cd KamilaUnified\Orchestrator && ..\venv\Scripts\python bridge_server.py"

:: Start OpenClaw (Clawdbot) in BACKGROUND (Minimizado)
:: Ajuste o caminho se necessário. Assumindo que Interface tem o package.json
start /min "Clawdbot (OpenClaw)" cmd /k "cd KamilaUnified\Interface && node scripts/run-node.mjs gateway"


:: Start Kamila Voice Interface (Foreground)
cd KamilaUnified\Brain
..\venv\Scripts\python kamila_v2.py

pause
