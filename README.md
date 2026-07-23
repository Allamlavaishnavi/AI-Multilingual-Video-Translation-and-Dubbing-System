# 🎙️ AI Multilingual Dubbing System

An end-to-end, automated AI video dubbing pipeline featuring zero-shot **Voice Cloning**, **Automatic Speech Recognition (ASR)**, **Machine Translation**, **Vocal/Background Separation**, and **Lip Synchronization** with a modern web interface powered by **Gradio**.

---

## 🌟 Key Features

- **🎙️ Zero-Shot Voice Cloning**: Preserves the original speaker's vocal characteristics, pitch, and timbre across 17+ languages using **Coqui XTTS v2**.
- **⚡ Fast & Accurate Transcription**: Uses **Faster-Whisper** for precise timestamped speech recognition.
- **🎧 Vocals & Background Separation**: Uses **Demucs** to separate vocal tracks from background audio so background music and ambient sounds are preserved.
- **🌐 Multilingual Machine Translation**: Translates spoken segments seamlessly using `deep-translator`.
- **👄 Lip Synchronization**: Uses **Wav2Lip** (with fallback to direct audio overlay) to align video mouth movements with target language speech.
- **🖥️ Modern Web Interface**: Clean, dark-themed Gradio web GUI with live updates.

---

## 📁 Repository Structure

```
dubbing/
└── AI_Multilingual_Dubbing/
    ├── app.py                 # Gradio Web Application
    ├── requirements.txt       # Project Python Dependencies
    ├── output_dubbed.mp4      # Default output video path
    ├── src/
    │   ├── pipeline.py        # End-to-end dubbing pipeline orchestrator
    │   ├── transcription.py   # Faster-Whisper ASR module
    │   ├── translation.py     # Translation module
    │   ├── tts.py             # Coqui XTTS v2 TTS & Voice Cloning
    │   ├── audio_utils.py     # FFmpeg, Demucs, and audio manipulation utilities
    │   └── lip_sync.py        # Wav2Lip integration script
    ├── models/                # Pre-trained models (e.g. Wav2Lip weights)
    └── data/                  # Temporary cache & generated audio files
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites

- **Python**: Version `3.8` to `3.10` (Required for Coqui TTS compatibility).
- **FFmpeg**: Installed and accessible in your system's PATH.

### 2. Environment Setup

```bash
# Navigate to the project directory
cd AI_Multilingual_Dubbing

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
# source venv/bin/activate

# Install required dependencies
pip install -r requirements.txt
```

### 3. Running the Web Application

```bash
python app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:7860
```

---

## 🌍 Supported Languages

The system supports dubbing and voice cloning into 17+ target languages:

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

## ⚙️ Architecture & Pipeline Overview

```mermaid
graph TD
    A[Input Video] --> B[FFmpeg Audio Extraction]
    B --> C[Demucs Vocal Separation]
    C -->|Background Track| G[Audio Mixer]
    C -->|Vocal Track| D[Faster-Whisper ASR]
    D --> E[Text Translation]
    E --> F[Coqui XTTS v2 Voice Cloning]
    F -->|Time Stretched Audio| G
    G --> H[Wav2Lip Lip-Sync]
    H --> I[Output Dubbed Video]
```

1. **Audio Extraction**: FFmpeg extracts audio from input video.
2. **Vocal Separation**: Demucs isolates vocals from background audio.
3. **ASR & Timestamps**: Faster-Whisper transcribes spoken words with precise start/end timing.
4. **Translation**: `deep-translator` converts transcription segments into the target language.
5. **Speech Synthesis**: Coqui XTTS v2 clones speaker voice characteristics and generates translated audio chunks.
6. **Time Stretching & Merging**: Generated speech chunks are stretched to fit timing windows and mixed back with ambient background audio.
7. **Lip Synchronization**: Wav2Lip syncs original facial movements with target language speech.

---

## 🛠️ Troubleshooting

- **`FFmpeg not found`**: Ensure FFmpeg binaries are installed and added to environment variables (`PATH`).
- **`ModuleNotFoundError: No module named 'TTS'`**: Ensure you are using Python 3.8 to 3.10 and running inside the virtual environment.
- **CUDA OOM Error**: For GPUs with lower VRAM, process shorter clips (under 30s) or run on CPU.

---

## 📜 License

Distributed under the MIT License.
