from utils.frame_extractor import extract_frames
from utils.pose_extractor import extract_dwpose
from utils.identity_adapter import load_identity
from utils.generator import load_pipeline, generate_frames
from utils.video_builder import build_video


def run_pipeline(image_path, video_path):
    extract_frames(video_path, "output/frames")
    extract_dwpose("output/frames", "output/poses")

    identity = load_identity(image_path)
    pipe = load_pipeline()

    generate_frames(
        pipe,
        identity,
        "output/poses",
        "output/generated"
    )

    build_video(
    
        "output/generated",
        "output/final.mp4"
    )

    return "output/final.mp4"

if __name__ == "__main__":
    run_pipeline("input/character.png", "input/motion.mp4")