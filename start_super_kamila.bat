@echo off
echo Starting Kamila Super Power...

:: Start the Bridge Server (Kamila + Agent-S)
start "Kamila Bridge" cmd /k "cd KamilaUnified\Orchestrator && ..\venv\Scripts\python bridge_server.py"

:: Start OpenClaw Gateway (adjust command based on package.json)
:: Assuming 'pnpm start' or similar runs the gateway
start "OpenClaw Gateway" cmd /k "cd KamilaUnified\Interface && pnpm start"

echo System Started.
