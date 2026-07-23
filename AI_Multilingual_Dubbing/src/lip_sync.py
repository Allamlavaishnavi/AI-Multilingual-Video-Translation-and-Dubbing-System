import os
import subprocess

def run_lip_sync(video_path, audio_path, output_path, wav2lip_dir="models/Wav2Lip"):
    """
    Runs Wav2Lip on the provided video and audio.
    Assumes that the Wav2Lip repository is cloned in `models/Wav2Lip` 
    and the weights are properly downloaded.
    
    If high quality is requested, one could use a modified Wav2Lip with GFPGAN 
    or run a post-processing pass with GFPGAN. Here we call the standard Wav2Lip inference script.
    """
    print("Running lip synchronization...")
    
    inference_script = os.path.join(wav2lip_dir, "inference.py")
    checkpoint_path = os.path.join(wav2lip_dir, "checkpoints", "wav2lip_gan.pth")
    
    if not os.path.exists(inference_script):
        print(f"Warning: Wav2Lip inference script not found at {inference_script}.")
        print("Please clone Wav2Lip into models/Wav2Lip and download checkpoints.")
        # Fallback: Just return the video with the new audio without lip sync
        from .audio_utils import merge_video_audio
        return merge_video_audio(video_path, audio_path, output_path)

    # Note: Wav2Lip requires the video to have an audio track to extract the face frames correctly in some versions,
    # but the --audio argument is the driving audio.
    cmd = [
        "python", inference_script,
        "--checkpoint_path", checkpoint_path,
        "--face", video_path,
        "--audio", audio_path,
        "--outfile", output_path,
        "--pads", "0", "10", "0", "0" # Often helps with chin cropping
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print(f"Lip-synced video saved to {output_path}")
        return output_path
    except subprocess.CalledProcessError as e:
        print(f"Wav2Lip failed: {e}")
        raise
