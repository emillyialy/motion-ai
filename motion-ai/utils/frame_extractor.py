import cv2
import os
import shutil

def extract_frames(video_path, output_dir):
    # Se já existir, limpa antes
    if os.path.exists(output_dir):
        if os.path.isfile(output_dir):
            os.remove(output_dir)
        else:
            shutil.rmtree(output_dir)

    os.makedirs(output_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imwrite(f"{output_dir}/frame_{count:04d}.png", frame)
        count += 1

    cap.release()
    return count