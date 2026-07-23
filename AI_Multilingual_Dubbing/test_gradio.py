import gradio as gr
from faster_whisper import WhisperModel

def test_whisper():
    print("In thread: Loading Whisper...")
    model = WhisperModel("base", device="cpu", compute_type="int8")
    print("In thread: Loaded!")
    return "Success"

with gr.Blocks() as demo:
    btn = gr.Button("Test")
    out = gr.Textbox()
    btn.click(test_whisper, outputs=out)

print("Starting...")
demo.launch(server_port=7861)
