import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import gradio as gr
from src.pipeline import run_dubbing_pipeline

# Target languages supported by Coqui XTTS v2
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Polish": "pl",
    "Turkish": "tr",
    "Russian": "ru",
    "Dutch": "nl",
    "Czech": "cs",
    "Arabic": "ar",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Hungarian": "hu",
    "Korean": "ko",
    "Hindi": "hi"
}

def process_video(video, target_lang_name):
    if video is None:
        return None, "Please upload a video file."
    
    target_lang_code = LANGUAGES[target_lang_name]
    output_path = "output_dubbed.mp4"
    
    try:
        # Run pipeline
        # Gradio provides the uploaded video as a temporary filepath
        result_video = run_dubbing_pipeline(video, target_lang_code, output_path)
        return result_video, f"Successfully dubbed video to {target_lang_name}!"
    except Exception as e:
        return None, f"An error occurred: {str(e)}"

# Custom CSS for modern styling
css = """
body {
    background: #0f172a; /* Dark slate background */
    color: #e2e8f0;
}
#app-container {
    max-width: 900px;
    margin: 0 auto;
    padding: 20px;
    background: #1e293b;
    border-radius: 12px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
}
h1, h2, h3 {
    color: #38bdf8;
    text-align: center;
    font-family: 'Inter', sans-serif;
}
.gradio-container {
    border: none !important;
}
.button-primary {
    background: linear-gradient(135deg, #38bdf8 0%, #3b82f6 100%);
    border: none;
    color: white;
    font-weight: bold;
    border-radius: 8px;
    transition: transform 0.2s, box-shadow 0.2s;
}
.button-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.5);
}
"""

with gr.Blocks(css=css, theme=gr.themes.Base()) as demo:
    with gr.Column(elem_id="app-container"):
        gr.Markdown("# 🎙️ AI Multilingual Dubbing System")
        gr.Markdown("### Upload a video to translate and dub with voice cloning and lip-sync.")
        
        with gr.Row():
            with gr.Column(scale=1):
                input_video = gr.Video(label="Upload Original Video")
                lang_dropdown = gr.Dropdown(
                    choices=list(LANGUAGES.keys()), 
                    value="Spanish", 
                    label="Target Language"
                )
                submit_btn = gr.Button("Start Dubbing", variant="primary", elem_classes="button-primary")
            
            with gr.Column(scale=1):
                output_video = gr.Video(label="Dubbed Video Output", interactive=False)
                status_text = gr.Textbox(label="Status", interactive=False)
        
        submit_btn.click(
            fn=process_video,
            inputs=[input_video, lang_dropdown],
            outputs=[output_video, status_text]
        )

if __name__ == "__main__":
    # Launch on localhost
    print("Starting Gradio server...")
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False)
