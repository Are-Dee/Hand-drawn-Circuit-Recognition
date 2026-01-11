# wire_skeleton.py
import cv2
import numpy as np

def extract_skeleton(image):
    """
    Extract a clean 0/1 binary skeleton from the circuit image.
    Ensures output matches original image size and contains exactly {0,1}.
    """

    img_h, img_w = image.shape[:2]

    # 1) Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2) Invert threshold for dark wires on light background
    _, th = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

    # 3) Morphological skeletonization
    skeleton = np.zeros_like(th, dtype=np.uint8)
    element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    done = False
    temp = th.copy()

    while not done:
        eroded = cv2.erode(temp, element)
        opened = cv2.dilate(eroded, element)
        diff = cv2.subtract(temp, opened)
        skeleton = cv2.bitwise_or(skeleton, diff)
        temp = eroded.copy()
        if cv2.countNonZero(temp) == 0:
            done = True

    # 4) Ensure binary {0,1}
    skeleton = (skeleton > 0).astype(np.uint8)

    # 5) OPTIONAL: apply thinning again for consistency
    # skeleton = cv2.ximgproc.thinning(skeleton)

    # 6) Ensure same size as input image
    skeleton = cv2.resize(skeleton, (img_w, img_h), interpolation=cv2.INTER_NEAREST)

    return skeleton
