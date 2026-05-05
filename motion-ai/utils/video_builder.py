import imageio
import os

def build_video(frames_dir, output_path, fps=24):
    frames = []

    for file in sorted(os.listdir(frames_dir)):
        frames.append(imageio.imread(os.path.join(frames_dir, file)))

    imageio.mimsave(output_path, frames, fps=fps)