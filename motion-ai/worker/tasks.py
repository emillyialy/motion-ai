from worker.celery_app import celery
import os
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_DIR, exist_ok=True)


@celery.task
def generate_video_task(
    job_id,
    image_path,
    video_path
):
    output_path = os.path.join(
        OUTPUT_DIR,
        f"{job_id}.mp4"
    )

    # teste temporário:
    # copia o vídeo enviado como se fosse o resultado
    shutil.copy(
        video_path,
        output_path
    )

    return {
        "status": "done",
        "output": output_path
    }