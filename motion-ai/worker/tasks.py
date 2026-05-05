from worker.celery_app import celery
from worker.mimic_runner import run_mimicmotion
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_DIR, exist_ok=True)


@celery.task
def generate_video_task(job_id, image_path, video_path):
    output_path = os.path.join(OUTPUT_DIR, f"{job_id}.mp4")

    try:
        final_video = run_mimicmotion(
            image_path=image_path,
            video_path=video_path,
            output_path=output_path
        )

        return {
            "status": "done",
            "output": final_video
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }