import cv2
import numpy as np
img = cv2.imread(r"C:\Users\Krish\OneDrive\Documents\Desktop\ML_engg\open cv\subject_one.png")
p =cv2.GaussianBlur(img, (21,21),0)
kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
q = cv2.filter2D(img,ddepth=-1, kernel=kernel)
cv2.imshow("original",img)
cv2.imshow( "middean blr", q)
cv2.waitKey(0)
cv2.destroyAllWindows()
