from elevenlabs import ElevenLabs
from elevenlabs import play
import io

e = ElevenLabs(api_key='test')
tts = e.text_to_speech

# Verificar stream
print('Stream:', tts.stream)
print('Convert:', tts.convert)

# Verificar a assinatura de stream
help(tts.stream)
