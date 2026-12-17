import cv2
import numpy as np
# canny h detection
img = cv2.imread('test.png',cv2.IMREAD_GRAYSCALE)
ret,thresh_img = cv2.threshold(img,10,255,cv2.THRESH_BINARY)


# edge = cv2.Canny(img, 200, 150,)


img  = np.zeros((300,300),dtype="uint8")
img2 = np.zeros((300,300),dtype="uint8")

cv2.circle(img, (150,150),100,255,-1)
cv2.rectangle(img2, (100,100), (250,250), 255, -1)
bitwise_and =cv2.bitwise_and(img,img2)
bitwise_or =cv2.bitwise_or(img,img2)
bitwise_not =cv2.bitwise_not(img,img2)

cv2.imshow("cicle",img)
cv2.imshow("rectangle",img2)
cv2.imshow("and",bitwise_and)
cv2.imshow("or",bitwise_or)
cv2.imshow("not",bitwise_not)

cv2.waitKey(0)
cv2.destroyAllWindows()