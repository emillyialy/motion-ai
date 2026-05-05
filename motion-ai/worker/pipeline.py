from diffusers import StableVideoDiffusionPipeline
import torch

pipe = None

def load_pipeline():
    global pipe

    if pipe is None:
        pipe = StableVideoDiffusionPipeline.from_pretrained(
            "stabilityai/stable-video-diffusion-img2vid-xt",
            torch_dtype=torch.float16,
            variant="fp16"
        )
        pipe.to("cuda")

    return pipe


def run_pipeline(image_path, video_path):
    pipe = load_pipeline()

    result = pipe(image_path)

    output_path = "outputs/output.mp4"

    return output_path