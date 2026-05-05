from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from celery.result import AsyncResult
from worker.celery_app import celery
from worker.tasks import generate_video_task
import shutil
import uuid
import os

router = APIRouter()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


@router.post("/generate")
async def generate(
    image: UploadFile = File(...),
    video: UploadFile = File(...)
):
    job_id = str(uuid.uuid4())

    image_path = os.path.join(
        UPLOAD_DIR,
        f"{job_id}_image.jpg"
    )

    video_path = os.path.join(
        UPLOAD_DIR,
        f"{job_id}_video.mp4"
    )

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    with open(video_path, "wb") as buffer:
        shutil.copyfileobj(video.file, buffer)

    task = generate_video_task.delay(
        job_id,
        image_path,
        video_path
    )

    return {
        "job_id": job_id,
        "task_id": task.id
    }


@router.get("/status/{task_id}")
def get_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery)

    return {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result
    }


@router.get("/download/{job_id}")
def download_video(job_id: str):
    file_path = os.path.join(
        OUTPUT_DIR,
        f"{job_id}.mp4"
    )

    if os.path.exists(file_path):
        return FileResponse(
            file_path,
            media_type="video/mp4",
            filename=f"{job_id}.mp4"
        )

    return {
        "error": "arquivo não encontrado"
    }
