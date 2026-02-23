"""
Verificar vozes disponiveis na conta ElevenLabs
"""
import os
from dotenv import load_dotenv

# Carregar .env
env_path = 'KamilaUnified/Brain/.env'
load_dotenv(env_path)
api_key = os.getenv('ELEVENLABS_API_KEY')

if not api_key:
    print("ERRO: API Key nao encontrada!")
    exit(1)

from elevenlabs import ElevenLabs

client = ElevenLabs(api_key=api_key)

# Listar vozes
print("Voces disponiveis na sua conta:")
print("=" * 50)

voices = client.voices.get_all()

for voice in voices.voices:
    print(f"\nNome: {voice.name}")
    print(f"  ID: {voice.voice_id}")
    print(f"  Categoria: {voice.category}")
    print(f"  Descricao: {voice.description[:100] if voice.description else 'N/A'}...")

print("\n" + "=" * 50)
print(f"Total de voces: {len(voices.voices)}")
