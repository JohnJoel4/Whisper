import torch, gradio as gr
from transformers import pipeline
device = 0 if torch.cuda.is_available() else -1
asr = pipeline("automatic-speech-recognition", model="openai/whisper-tiny", device=device)
def transcribe(audio_path):
    if audio_path is None: return "Upload or record audio first."
    return asr(audio_path)["text"]
gr.Interface(transcribe, gr.Audio(type="filepath"), gr.Textbox(label="Transcript"), title="Whisper Speech-to-Text").launch()
