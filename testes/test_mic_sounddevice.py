import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import time
import os

def test_mic(duration=10, filename="teste_mic.wav"):
    print(f"🎙️ Iniciando teste de gravação de {duration} segundos...")
    print("Fale agora!")
    
    # Taxa de amostragem
    fs = 44100  
    
    # Gravação
    try:
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16') # mono
        sd.wait()  # Aguarda o fim da gravação
        print("✅ Gravação concluída!")
        
        # Salvar arquivo
        wav.write(filename, fs, recording)
        print(f"📁 Arquivo salvo em: {os.path.abspath(filename)}")
        
        # Reproduzir (opcional - requer sounddevice output ou player externo)
        # Vamos apenas confirmar que o arquivo existe e tem tamanho > 0
        if os.path.exists(filename) and os.path.getsize(filename) > 0:
            print(f"📊 Tamanho do arquivo: {os.path.getsize(filename)} bytes")
            print("🔊 Teste de reprodução (se possível)...")
            try:
                sd.play(recording, fs)
                sd.wait()
                print("✅ Reprodução concluída!")
            except Exception as e:
                print(f"⚠️ Não foi possível reproduzir automaticamente: {e}")
        else:
            print("❌ Erro: Arquivo de áudio não foi criado corretamente.")
            
    except Exception as e:
        print(f"❌ Erro ao gravar: {e}")
        print("Dica: Verifique se o dispositivo de entrada (microfone) está definido como padrão no Windows.")

if __name__ == "__main__":
    test_mic()
