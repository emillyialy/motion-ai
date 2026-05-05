import os
import shutil
import subprocess
import yaml


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIMIC_DIR = os.path.join(BASE_DIR, "models", "MimicMotion")


def run_mimicmotion(image_path: str, video_path: str, output_path: str) -> str:
    if not os.path.exists(MIMIC_DIR):
        raise FileNotFoundError(
            f"MimicMotion não encontrado em: {MIMIC_DIR}"
        )

    config_path = os.path.join(MIMIC_DIR, "configs", "api_test.yaml")

    config = {
        "test_cases": [
            {
                "ref_image_path": image_path,
                "motion_video_path": video_path,
                "num_frames": 72,
                "resolution": [576, 1024],
                "frames_overlap": 6,
                "num_inference_steps": 25,
                "noise_aug_strength": 0.02,
                "guidance_scale": 2.0,
                "sample_stride": 2,
                "fps": 15,
                "seed": 42,
            }
        ],
        "output_dir": os.path.dirname(output_path),
        "pretrained_model_name_or_path": "stabilityai/stable-video-diffusion-img2vid-xt-1-1",
        "checkpoint_path": os.path.join(MIMIC_DIR, "models", "MimicMotion_1-1.pth"),
    }

    with open(config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(config, f, allow_unicode=True)

    env = os.environ.copy()
    env["PYTORCH_CUDA_ALLOC_CONF"] = "max_split_size_mb:256"

    command = [
        "python",
        "inference.py",
        "--inference_config",
        config_path,
    ]

    result = subprocess.run(
        command,
        cwd=MIMIC_DIR,
        env=env,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(
            "Erro ao rodar MimicMotion:\n"
            + result.stdout
            + "\n"
            + result.stderr
        )

    possible_outputs = []
    for root, _, files in os.walk(os.path.dirname(output_path)):
        for file in files:
            if file.lower().endswith(".mp4"):
                possible_outputs.append(os.path.join(root, file))

    if not possible_outputs:
        raise FileNotFoundError("MimicMotion terminou, mas nenhum .mp4 foi encontrado.")

    latest_video = max(possible_outputs, key=os.path.getmtime)
    shutil.copy(latest_video, output_path)

    return output_path