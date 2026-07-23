import os
import torch
import librosa
import soundfile as sf
from TTS.api import TTS
from pydub import AudioSegment
from .audio_utils import time_stretch_audio

def generate_dubbed_vocals(segments, original_vocals_path, target_lang, output_path, temp_dir="data/temp"):
    """
    Generates dubbed vocals using XTTS-v2 for voice cloning and emotion preservation.
    """
    os.makedirs(temp_dir, exist_ok=True)
    
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Loading TTS model on {device}...")
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)

    # Dictionary for target languages since XTTS requires specific ISO codes
    # Example: 'en', 'es', 'fr', 'de', 'it', 'pt', 'pl', 'tr', 'ru', 'nl', 'cs', 'ar', 'zh-cn', 'ja', 'hu', 'ko', 'hi'
    # We assume target_lang is already a compatible code.
    
    final_audio = AudioSegment.empty()
    original_audio = AudioSegment.from_file(original_vocals_path)
    
    current_time_ms = 0

    for i, segment in enumerate(segments):
        start_ms = int(segment['start'] * 1000)
        end_ms = int(segment['end'] * 1000)
        target_duration = segment['end'] - segment['start']
        text = segment['text']
        
        # Add silence if there's a gap between segments
        if start_ms > current_time_ms:
            silence_duration = start_ms - current_time_ms
            final_audio += AudioSegment.silent(duration=silence_duration)
            current_time_ms = start_ms

        if not text.strip():
            # If no text, just add silence
            final_audio += AudioSegment.silent(duration=end_ms - start_ms)
            current_time_ms = end_ms
            continue

        # Extract the original audio chunk to use as voice reference
        chunk = original_audio[start_ms:end_ms]
        reference_path = os.path.join(temp_dir, f"ref_chunk_{i}.wav")
        chunk.export(reference_path, format="wav")

        # Generate the new audio
        generated_path = os.path.join(temp_dir, f"gen_chunk_{i}.wav")
        try:
            tts.tts_to_file(
                text=text,
                speaker_wav=reference_path,
                language=target_lang,
                file_path=generated_path
            )
            
            # Time-stretch the generated audio to match the original duration exactly
            stretched_path = os.path.join(temp_dir, f"stretched_chunk_{i}.wav")
            time_stretch_audio(generated_path, target_duration, stretched_path)
            
            # Append to final audio
            dubbed_chunk = AudioSegment.from_file(stretched_path)
            final_audio += dubbed_chunk
            
        except Exception as e:
            print(f"Failed to synthesize segment {i} ({text}): {e}")
            # Fallback: add silence of the target duration
            final_audio += AudioSegment.silent(duration=end_ms - start_ms)
            
        current_time_ms = end_ms

    final_audio.export(output_path, format="wav")
    print(f"Exported dubbed vocals to {output_path}")
    return output_path
