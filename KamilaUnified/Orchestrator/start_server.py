#!/usr/bin/env python3
"""Inicia o Bridge Server em background"""
import subprocess
import sys
import os

# Muda para o diretório do script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Inicia o servidor em background
print("Iniciando Bridge Server na porta 5001...")
process = subprocess.Popen(
    [sys.executable, "bridge_server.py"],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1
)

print(f"Bridge Server iniciado! PID: {process.pid}")
print("Pressione Ctrl+C para parar ou feche esta janela")

# Mantém o processo rodando
try:
    for line in process.stdout:
        print(line.rstrip())
except KeyboardInterrupt:
    print("\nParando Bridge Server...")
    process.terminate()
    process.wait()
