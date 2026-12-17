import numpy as np
import cv2

def get_limits(color):
    """
    color: BGR list or tuple, e.g. [0, 255, 255]
    returns: (lowerLimit, upperLimit) as numpy.uint8 arrays in HSV space
    """
    c = np.uint8([[color]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    h = int(hsvC[0, 0, 0])
    
    # clamp hue to OpenCV range [0,179]
    lower_h = max(h - 10, 0)
    upper_h = min(h + 10, 179)

    lowerLimit = (lower_h, 100, 100)
    upperLimit = (upper_h, 255, 255)

    lowerLimit = np.array(lowerLimit, dtype=np.uint8)
    upperLimit = np.array(upperLimit, dtype=np.uint8)

    return lowerLimit, upperLimit
   

   