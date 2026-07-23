import os
import subprocess
import ffmpeg
import librosa
import soundfile as sf
import numpy as np
from pydub import AudioSegment

def extract_audio(video_path, output_audio_path):
    """Extracts audio from a video file."""
    try:
        ffmpeg.input(video_path).output(output_audio_path, acodec='pcm_s16le', ac=1, ar='16k').overwrite_output().run(quiet=True)
        return output_audio_path
    except ffmpeg.Error as e:
        print(f"Error extracting audio: {e.stderr.decode()}")
        raise

def separate_vocals(audio_path, output_dir):
    """
    Uses Demucs to separate vocals and background noise.
    Outputs will be saved in output_dir/htdemucs/audio_filename/
    """
    print("Separating vocals from background using Demucs...")
    # Demucs command line tool is used here for simplicity and robustness
    cmd = ["demucs", "--two-stems=vocals", "-o", output_dir, audio_path]
    subprocess.run(cmd, check=True)
    
    base_name = os.path.splitext(os.path.basename(audio_path))[0]
    vocals_path = os.path.join(output_dir, "htdemucs", base_name, "vocals.wav")
    no_vocals_path = os.path.join(output_dir, "htdemucs", base_name, "no_vocals.wav")
    
    return vocals_path, no_vocals_path

def merge_audio(vocal_path, background_path, output_path):
    """Merges dubbed vocals with original background audio."""
    vocals = AudioSegment.from_file(vocal_path)
    background = AudioSegment.from_file(background_path)
    
    # Ensure they have the same duration by padding or trimming
    if len(vocals) > len(background):
        background = background + AudioSegment.silent(duration=len(vocals) - len(background))
    elif len(background) > len(vocals):
        vocals = vocals + AudioSegment.silent(duration=len(background) - len(vocals))
        
    merged = background.overlay(vocals)
    merged.export(output_path, format="wav")
    return output_path

def time_stretch_audio(audio_path, target_duration, output_path):
    """Stretches or compresses audio to match a target duration while preserving pitch."""
    y, sr = librosa.load(audio_path, sr=None)
    current_duration = librosa.get_duration(y=y, sr=sr)
    
    # Calculate stretch rate. If rate > 1, it speeds up; if rate < 1, it slows down.
    rate = current_duration / target_duration
    
    # Use librosa's time_stretch
    y_stretched = librosa.effects.time_stretch(y, rate=rate)
    
    sf.write(output_path, y_stretched, sr)
    return output_path

def merge_video_audio(video_path, audio_path, output_path):
    """Merges a new audio track with an existing video, replacing the old audio."""
    try:
        video = ffmpeg.input(video_path)
        audio = ffmpeg.input(audio_path)
        
        ffmpeg.output(video.video, audio.audio, output_path, vcodec='copy', acodec='aac').overwrite_output().run(quiet=True)
        return output_path
    except ffmpeg.Error as e:
        print(f"Error merging video and audio: {e.stderr.decode()}")
        raise
