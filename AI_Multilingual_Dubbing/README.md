# 🎙️ AI Multilingual Dubbing System

An end-to-end AI Video Dubbing solution with high-fidelity **Voice Cloning**, **Automatic Speech Recognition (ASR)**, **Neural Machine Translation**, **Audio-Vocal Separation**, and **Lip Synchronization**, featuring a dark-themed interactive Web UI powered by **Gradio**.

---

## 🌟 Key Features

- **🎙️ Zero-Shot Voice Cloning**: Clones the speaker's original voice characteristics, emotion, and tone in 17+ languages using **Coqui XTTS v2**.
- **⚡ High Precision ASR**: Transcribes speech with precise segment timestamps using **Faster-Whisper**.
- **🎧 Demucs Vocal & Instrumental Separation**: Isolates original vocals for voice cloning reference while preserving background music/audio.
- **🌐 Multilingual Machine Translation**: Powered by `deep-translator` for accurate target language translation.
- **👄 Wav2Lip Lip Synchronization**: Aligns video lip movements to dubbed audio tracks.
- **🖥️ Gradio Web Application**: Accessible, customizable, modern UI.

---

## 📁 Project Layout

```
AI_Multilingual_Dubbing/
├── app.py                 # Gradio Web Interface
├── requirements.txt       # Project Dependencies
├── output_dubbed.mp4      # Default output location
├── src/
│   ├── pipeline.py        # End-to-end dubbing pipeline execution
│   ├── transcription.py   # Faster-Whisper ASR module
│   ├── translation.py     # Machine Translation module
│   ├── tts.py             # Coqui XTTS v2 TTS & Voice Cloning
│   ├── audio_utils.py     # FFmpeg & Demucs audio processing utilities
│   └── lip_sync.py        # Wav2Lip integration script
├── models/                # Pre-trained model checkpoints (e.g. Wav2Lip)
└── data/                  # Temporary cache & synthesized output files
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites

- **Python Version**: `3.8`, `3.9`, or `3.10` (Required for Coqui TTS compatibility).
- **FFmpeg**: Must be installed on your system and included in `PATH`.

### 2. Installation Steps

1. Activate your virtual environment and navigate to this folder:
   ```bash
   cd AI_Multilingual_Dubbing
   python -m venv venv
   ```

2. Activate environment:
   - **Windows PowerShell**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows Command Prompt**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Linux / macOS**:
     ```bash
     source venv/bin/activate
     ```

3. Install project dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Launch Web Application

Run the application with:
```bash
python app.py
```

Then navigate to `http://127.0.0.1:7860` in your web browser.

---

## 🌍 Supported Languages

The system supports voice cloning and dubbing into 17+ languages:

| Language | Code | Language | Code |
| :--- | :--- | :--- | :--- |
| **English** | `en` | **Spanish** | `es` |
| **French** | `fr` | **German** | `de` |
| **Italian** | `it` | **Portuguese** | `pt` |
| **Polish** | `pl` | **Turkish** | `tr` |
| **Russian** | `ru` | **Dutch** | `nl` |
| **Czech** | `cs` | **Arabic** | `ar` |
| **Chinese** | `zh-cn` | **Japanese** | `ja` |
| **Hungarian** | `hu` | **Korean** | `ko` |
| **Hindi** | `hi` | | |

---

## ⚙️ How It Works (Pipeline Steps)

1. **Audio Extraction**: `ffmpeg-python` extracts raw audio from video.
2. **Audio Separation**: `demucs` separates speech vocals (`vocals.wav`) from ambient background music (`no_vocals.wav`).
3. **ASR & Timestamps**: `faster-whisper` yields text segments with precise timestamps.
4. **Translation**: `deep-translator` translates original segments into target language text.
5. **Speech Synthesis & Voice Cloning**: `Coqui XTTS-v2` synthesizes target language audio using reference vocal clips.
6. **Time Stretching & Audio Merge**: `pydub` & `librosa` time-stretch synthesized chunks to match timestamp windows and combine speech with background audio.
7. **Lip-Sync**: `Wav2Lip` aligns original face frames to synthesized audio.

---

## 🛠️ Troubleshooting

- **`FFmpeg not found`**: Ensure FFmpeg binaries are installed and accessible in System PATH.
- **`ModuleNotFoundError: No module named 'TTS'`**: Ensure Python version is strictly 3.8-3.10 and dependencies are installed in virtual environment.
- **Lip-Sync Fallback**: If `models/Wav2Lip` checkpoint is absent, the system gracefully falls back to audio-video overlay without failing.

---

## 📜 License

MIT License.
