import cv2

# Load the image
image = cv2.imread(r"C:\Users\Krish\OneDrive\Documents\Desktop\ML_engg\open cv\aka.jpg")

# Load the pre-trained Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Convert to grayscale for detection
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect faces
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

# Blur each detected face
for (x, y, w, h) in faces:
    # Extract face region
    face_roi = image[y:y+h, x:x+w]
    
    # Apply Gaussian blur
    blurred_face = cv2.GaussianBlur(face_roi, (51, 51), 30)
    
    # Replace the face region with blurred version
    image[y:y+h, x:x+w] = blurred_face

# Show the result
cv2.imshow("Blurred Faces", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save output
cv2.imwrite("output.jpg", image)
