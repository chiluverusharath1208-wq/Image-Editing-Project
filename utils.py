import cv2
import numpy as np
from PIL import Image
import io

# convert PIL image to OpenCV format
def pil_to_cv(img):
    arr = np.array(img)
    return cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

# convert OpenCV image to PIL
def cv_to_pil(img):
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return Image.fromarray(rgb)

# convert image to bytes (for download)
def img_to_bytes(img):
    pil_img = cv_to_pil(img)
    buffer = io.BytesIO()
    pil_img.save(buffer, format="PNG")
    return buffer.getvalue()