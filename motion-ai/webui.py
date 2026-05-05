import gradio as gr
from app import run_pipeline

def process(image, video):
    return run_pipeline(image, video)

app = gr.Interface(
    fn=process,
    inputs=[gr.Image(type="filepath"), gr.Video()],
    outputs=gr.Video(),
    title="Motion AI Pro"
)

app.launch()