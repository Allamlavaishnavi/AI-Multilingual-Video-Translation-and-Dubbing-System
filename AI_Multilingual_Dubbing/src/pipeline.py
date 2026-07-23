import os
from .audio_utils import extract_audio, separate_vocals, merge_audio, merge_video_audio
from .transcription import transcribe_audio
from .translation import translate_text_segments
from .tts import generate_dubbed_vocals
from .lip_sync import run_lip_sync

def run_dubbing_pipeline(video_path, target_lang_code, output_video_path, temp_dir="data/temp"):
    os.makedirs(temp_dir, exist_ok=True)
    
    # 1. Extract audio from video
    print("Step 1: Extracting audio...")
    full_audio_path = os.path.join(temp_dir, "full_audio.wav")
    extract_audio(video_path, full_audio_path)
    
    # 2. Separate vocals and background
    print("Step 2: Separating vocals and background...")
    vocals_path, bg_path = separate_vocals(full_audio_path, temp_dir)
    
    # 3. Transcribe original vocals
    print("Step 3: Transcribing vocals...")
    segments, source_lang = transcribe_audio(vocals_path)
    
    # 4. Translate text segments
    print("Step 4: Translating text...")
    translated_segments = translate_text_segments(segments, source_lang=source_lang, target_lang=target_lang_code)
    
    # 5. Generate Dubbed Vocals (Voice Cloning & TTS)
    print("Step 5: Generating dubbed vocals...")
    dubbed_vocals_path = os.path.join(temp_dir, "dubbed_vocals.wav")
    generate_dubbed_vocals(translated_segments, vocals_path, target_lang_code, dubbed_vocals_path, temp_dir)
    
    # 6. Merge dubbed vocals with original background
    print("Step 6: Merging dubbed vocals with background...")
    final_audio_path = os.path.join(temp_dir, "final_audio.wav")
    merge_audio(dubbed_vocals_path, bg_path, final_audio_path)
    
    # 7. Lip-sync the video with the final audio
    print("Step 7: Lip-syncing...")
    run_lip_sync(video_path, final_audio_path, output_video_path)
    
    print(f"Pipeline completed successfully! Output saved to {output_video_path}")
    return output_video_path
