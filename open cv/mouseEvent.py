import cv2
import numpy as np
import os
[print(i) for i in dir(cv2) if 'EVENT' in i]

img = cv2.imread("subject_one.png")
def click_event(event,x,y,flags,param):
 if event == cv2.EVENT_LBUTTONDOWN:
    print(x,y)
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img,f"{x},{y}",(x,y),font,1,(255,0,0),2)
    cv2.imshow("img",img)



 if event == cv2.EVENT_RBUTTONDOWN:
  print(x, y)
  font = cv2.FONT_HERSHEY_SIMPLEX
  b,r,g = img[y,x]
  cv2.putText(img,f"{b},{g},{r}",(x,y),font,1,(255,255,0),2)
  cv2.imshow("img",img)



if __name__ =="__main__":
 img = cv2.imread("subject_one.png", 1)
 cv2.imshow("img",img)
 cv2.setMouseCallback("img",click_event)
 cv2.waitKey(0)
 cv2.destroyAllWindows()

