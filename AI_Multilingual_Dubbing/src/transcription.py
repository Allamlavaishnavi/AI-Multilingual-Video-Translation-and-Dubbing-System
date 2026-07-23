from faster_whisper import WhisperModel

def transcribe_audio(audio_path, model_size="tiny"):

    print("========== TRANSCRIPTION START ==========")

    try:
        print("Loading Whisper model...")

        model = WhisperModel(
            model_size,
            device="cpu",
            compute_type="int8"
        )

        print("Model loaded successfully.")

        print(f"Audio path: {audio_path}")

        print("Starting transcription...")

        segments, info = model.transcribe(
            audio_path,
            beam_size=1
        )

        print("Transcription generator created.")

        transcription_data = []

        for segment in segments:

            print("Segment detected.")

            print(segment.text)

            transcription_data.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text.strip()
            })

        print("========== TRANSCRIPTION SUCCESS ==========")

        return transcription_data, info.language

    except Exception as e:

        print("========== TRANSCRIPTION FAILED ==========")

        import traceback
        traceback.print_exc()

        return None, None