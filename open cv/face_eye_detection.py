import cv2

# Load Haar cascades
f_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
e_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

# Read image
img = cv2.imread(r"C:\Users\Krish\OneDrive\Documents\Desktop\ML_engg\open cv\aka.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect faces
faces = f_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    roi_gray = gray[y:y+h, x:x+w]
    roi_color = img[y:y+h, x:x+w]

    # Detect eyes inside face
    eyes = e_cascade.detectMultiScale(
        roi_gray,
        scaleFactor=1.1,
        minNeighbors=10,
        minSize=(30, 30)   # Ignore tiny detections
    )

    for (ex, ey, ew, eh) in eyes:
        # Filter: only keep eyes in upper half of face
        if ey + eh/2 < h/2:
            cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)

cv2.imshow("Face & Eyes", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

