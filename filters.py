import cv2
import numpy as np

# blur
def blur_image(img, k):
    if k <= 1:
        return img
    return cv2.GaussianBlur(img, (k, k), 0)


# sharpness
def sharpen_image(img, val):
    kernel = np.array([[0, -1, 0],
                       [-1, 5 + val, -1],
                       [0, -1, 0]])
    return cv2.filter2D(img, -1, kernel)


# brightness + contrast
def adjust_bc(img, alpha, beta):
    return cv2.convertScaleAbs(img, alpha=alpha, beta=beta)


# edge detection
def detect_edges(img, t1, t2):
    edges = cv2.Canny(img, t1, t2)
    return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)


# grayscale
def to_gray(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)