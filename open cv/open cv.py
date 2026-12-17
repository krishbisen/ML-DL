import cv2
import os

img = cv2.imread(r)
gray =cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
th , threshed = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY|cv2.THRESH_OTSU)
cnts = cv2.findContours(threshed, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)[-2]

# filter by the area

s1 = 3
s2 = 20

xcnt = []
for cnt in cnts :

    if s1<cv2.contourArea(cnt)<s2 :
        xcnt.append(cnt)


print("\nDots number: {}".format(len(xcnt)))            


cv2.imshow("image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows() 


