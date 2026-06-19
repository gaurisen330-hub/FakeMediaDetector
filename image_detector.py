import cv2
import numpy as np

def check_image(path):
    img = cv2.imread(path)

    if img is None:
        return "Invalid Image ❌"

    brightness = np.mean(img)

    if brightness > 100:
        return "REAL IMAGE ✅"
    else:
        return "FAKE IMAGE ❌"