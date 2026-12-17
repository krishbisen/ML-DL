import cv2
import numpy as np


cap = cv2.VideoCapture(r"C:\Users\Krish\python\sub2.mp4")
frames, cnt = [],0
while True :
    ret,frame = cap.read()
    if not ret :
        break
    cv2.imwrite(f"frames/{cnt}.jpg",frame)
    frames.append(frame)
    cnt+=1
cap.release()

for f in frames :
    cv2.imshow("frame", f)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break   

for f in reversed(frames):
    cv2.imshow("frame", f)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break   
cv2.release()    
cv2.destroyAllWindows()
        
