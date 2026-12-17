import cv2 
import os
img =cv2.imread(r"C:\Users\Krish\python\test.png")
if img is None:
    print("img is not found")
else:
  print("loading")
# (h, w) = img.shape[:2]
# center = (w//2, h//2)
# M = cv2.getRotationMatrix2D(center, 90, 0.5)
# rotated = cv2.warpAffine(img, M, (w, h))

# flip_h = cv2.flip(img,-1 )
# pt1 = (40,40)
# center = (500,500)
# color = (255,0,0)
# thikness = -1
# radius = 
# cv2.circle(img, center,radius,  color,thikness)


cv2.putText(img,"hello this eagle",(100,100), cv2.FONT_HERSHEY_COMPLEX, 1.2, (250,0,0),2)

cv2.imshow("TEXTING ON THE IMMAGE", img)
cv2.waitKey(0) 
cv2.destroyAllWindows()