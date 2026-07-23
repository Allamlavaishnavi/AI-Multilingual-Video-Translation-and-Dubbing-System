import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
from src.pipeline import run_dubbing_pipeline
import numpy as np
import wave

# Create dummy video
os.makedirs("data/temp", exist_ok=True)
dummy_audio = "data/temp/dummy.wav"
with wave.open(dummy_audio, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(44100)
    w.writeframes(np.zeros(44100 * 2, dtype=np.int16).tobytes())

print("Running pipeline...")
# mock extract_audio to just copy the dummy audio
import shutil
import src.audio_utils
src.audio_utils.extract_audio = lambda v, a: shutil.copy(dummy_audio, a)
src.audio_utils.merge_audio = lambda a, b, c: shutil.copy(dummy_audio, c)
src.audio_utils.merge_video_audio = lambda a, b, c: None
src.audio_utils.run_lip_sync = lambda a, b, c: None

try:
    run_dubbing_pipeline("dummy.mp4", "es", "output.mp4")
except Exception as e:
    print(f"Exception caught: {e}")
print("Test completed.")
