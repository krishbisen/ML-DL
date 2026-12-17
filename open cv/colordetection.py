import numpy as np
import cv2
from util import get_limits

yellow = [0, 255, 255]
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # get_limits should return (lowerLimit, upperLimit)
    lowerLimit, upperLimit = get_limits(color=yellow)

    lower = np.array(lowerLimit, dtype=np.uint8)
    upper = np.array(upperLimit, dtype=np.uint8)

    mask = cv2.inRange(hsvImage, lower, upper)

    # find contours and draw bounding box
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    bbox = None
    if contours:
        c = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(c)
        bbox = (x, y, x + w, y + h)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 5)

    print(bbox)

    cv2.imshow("frame", frame)
    cv2.imshow("mask", mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

