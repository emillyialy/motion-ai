from diffusers import StableVideoDiffusionPipeline
import torch
import os
from PIL import Image

from config import MIMIC_MODEL


def load_pipeline():
    pipe = StableVideoDiffusionPipeline.from_pretrained(
        MIMIC_MODEL,
        torch_dtype=torch.float16,
        variant="fp16"
    )

    pipe.to("cuda")
    return pipe


def generate_frames(pipe, identity_img, pose_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    identity_img = identity_img.resize((1024, 576))

    result = pipe(
        identity_img,
        num_frames=25,
        decode_chunk_size=8
    )

    frames = result.frames[0]

    for i, frame in enumerate(frames):
        frame.save(
            os.path.join(output_dir, f"frame_{i:04d}.png")
        )