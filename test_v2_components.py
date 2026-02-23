import sys
import os

# Mock modules to test logic without hardware
sys.path.append(os.path.join(os.path.dirname(__file__), 'KamilaUnified', 'Brain'))

print("Testing Kamila v2 Components...")

# 1. Test Gemini
try:
    from KamilaUnified.Brain.modules.gemini_brain import GeminiBrain
    print("✅ Gemini Module Import: Success")
    # brain = GeminiBrain() # Requires API Key, tested in real run
except Exception as e:
    print(f"⚠️ Gemini Module Import Warning (might need API key): {e}")

# 2. Test ElevenLabs
try:
    from KamilaUnified.Brain.modules.elevenlabs_tts import speak
    print("✅ ElevenLabs Module Import: Success")
except ImportError as e:
    print(f"❌ ElevenLabs Module Import Failed: {e}")

# 3. Test Whisper
try:
    from KamilaUnified.Brain.modules.whisper_stt import WhisperSTT
    print("✅ Whisper Module Import: Success")
except ImportError as e:
    print(f"❌ Whisper Module Import Failed: {e}")

print("Dry Run Complete.")
