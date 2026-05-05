import os
import shutil
from controlnet_aux import DWposeDetector
from PIL import Image

def extract_dwpose(input_dir, output_dir):
    if os.path.exists(output_dir):
        if os.path.isfile(output_dir):
            os.remove(output_dir)
        else:
            shutil.rmtree(output_dir)

    os.makedirs(output_dir, exist_ok=True)

    detector = DWposeDetector()

    for file in os.listdir(input_dir):
        if file.endswith(".png"):
            img_path = os.path.join(input_dir, file)
            image = Image.open(img_path)

            pose = detector(image)
            pose.save(os.path.join(output_dir, file))