#!/usr/bin/env python3
"""Teste da integração do Agent S via Bridge Server"""
import sys
import os

# Adiciona o diretório ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from kami_skills import KamilaSkills

print("=" * 50)
print("TESTE DE INTEGRACAO KAMILA SKILLS")
print("=" * 50)

# Inicializa
skills = KamilaSkills()

# Testa ação
print("\nTestando ação de clique...")
result = skills.perform_action("clique em 100 100")
print(f"Resultado: {result}")

print("\nTeste concluído!")
