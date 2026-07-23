from deep_translator import GoogleTranslator

def translate_text_segments(segments, source_lang='auto', target_lang='en'):
    """
    Translates a list of text segments to the target language.
    segments format: [{'start': float, 'end': float, 'text': str}, ...]
    """
    print(f"Translating {len(segments)} segments to '{target_lang}'...")
    translator = GoogleTranslator(source=source_lang, target=target_lang)
    
    translated_segments = []
    for segment in segments:
        original_text = segment['text']
        # If the text is empty or too short, keep it as is
        if len(original_text.strip()) == 0:
            translated_text = ""
        else:
            try:
                translated_text = translator.translate(original_text)
            except Exception as e:
                print(f"Translation error for text '{original_text}': {e}")
                translated_text = original_text # Fallback to original text

        translated_segments.append({
            "start": segment["start"],
            "end": segment["end"],
            "text": translated_text,
            "original_text": original_text
        })
        print(f"Translated: '{original_text}' -> '{translated_text}'")

    return translated_segments
