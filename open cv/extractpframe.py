import cv2 
import numpy as np
import os


vid = cv2.VideoCapture(r"C:\Users\Krish\python\sub2.mp4")
count,success = 0, True
while success:
    success, img =vid.read() # read frame
    if success:
        cv2.imwrite(f"frame{count}.jpg", img)  #save frame as jpg file
        count += 1


vid.release()


