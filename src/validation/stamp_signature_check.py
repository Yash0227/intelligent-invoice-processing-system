import cv2
import numpy as np

def advanced_stamp_signature_check(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Reduce noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Threshold to detect dark objects
    _, thresh = cv2.threshold(
        blurred,
        150,
        255,
        cv2.THRESH_BINARY_INV
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    stamp_detected = 0
    signature_detected = 0

    height, width = gray.shape

    for cnt in contours:
        area = cv2.contourArea(cnt)

        if area < 800:
            continue

        x, y, w, h = cv2.boundingRect(cnt)
        aspect_ratio = w / float(h)

        # ---------------- Stamp Detection ----------------
        # Medium-large solid region (usually round/oval)
        if 3000 < area < 40000:
            stamp_detected = 1

        # ---------------- Signature Detection ----------------
        # Must be:
        # - medium area
        # - wide horizontal shape
        # - located in bottom 40% of page

        if (
            1000 < area < 25000 and
            3 < aspect_ratio < 15 and
            y > height * 0.6
        ):
            signature_detected = 1

    return stamp_detected, signature_detected
