import cv2
cap = cv2.VideoCapture(0)
# print("do you want to record the vedio yes or no:")
# framew = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# frameh = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# print(framew, frameh)
# codec = cv2.VideoWriter_fourcc(*'XVID')
# out = cv2.VideoWriter('my vedio.avi', codec, 600.0, (framew, frameh))
# while True:
#     success,image = cap.read()
#     if not success:
#         print("cannot read the frame")
#         break

#     out.write(image)
#     cv2.imshow("recording live", image)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("quitting....")
#         break

   
  
while True:
    ret, frame =cap.read()

    if not ret:
        print("failed to grab frame")
        break

    cv2.imshow("webcam", frame )
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("quitting....")
        break


cap.release()
cv2.destroyAllWindows()        