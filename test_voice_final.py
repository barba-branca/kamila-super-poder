import sys
import os
import time

# Adiciona o caminho para importar os módulos
sys.path.append(os.path.join(os.getcwd(), 'KamilaUnified', 'Brain'))

try:
    from KamilaUnified.Brain.modules.elevenlabs_tts import speak
    print("🔊 Iniciando Teste de Áudio...")
    speak("Sistema SAKA online. Sintonizando interface auditiva da Kamila. V 2 ponto 0 pronta.")
    print("✅ Áudio enviado para ElevenLabs.")
except Exception as e:
    print(f"❌ Erro no teste de áudio: {e}")
