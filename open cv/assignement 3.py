

import cv2

print("Choose option:")
print("1. Just Webcam Live View")
print("2. Record Video from Webcam")

choice = input("Enter 1 or 2: ")

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot access webcam")
    exit()

if choice == "1":
    print("Press 'q' to quit live view.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Webcam Live", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

elif choice == "2":
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter('recorded_video.avi', fourcc, 20.0, (640, 480))

    print("Recording started... Press 'q' to stop.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        out.write(frame)
        cv2.imshow("Recording", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    out.release()
    print("Video saved as recorded_video.avi")

else:
    print("Invalid choice")

cap.release()
cv2.destroyAllWindows()
