# import cv2
# import numpy as np
# import argparse
# import os

# ref_point = []
# crop = False 
# def shape_selection(event, x, y, flags, param):
#     global ref_point, crop
#     if event == cv2.EVENT_LBUTTONDOWN:
#         ref_point = [(x, y)]
#     elif event == cv2.EVENT_LBUTTONUP:  
#         ref_point.append((x, y))

#         cv2.rectangle(image, ref_point[0], ref_point[1], (0, 255, 0), 2)
#         cv2.imshow("image", image)

# # construct the argument parse and parse the arguments
# ap = argparse.ArgumentParser()
# ap.add_argument("-i", "--image", required=True, help="Path to the image")
# args = vars(ap.parse_args())


# # load the image, clone it, and setup the mouse callback function

# image = cv2.imread(args["image"])
# clone = image.copy()
# cv2.namedWindow("image")
# cv2.setMouseCallback("image", shape_selection)  


# while True:
#     cv2.imshow("image", image)
#     key = cv2.waitKey(1) & 0xFF
#     if key == ord("r"):
#         image = clone.copy()
#     elif key == ord("c"):
#         break

# if len(ref_point) == 2:
#     crop_img = clone[ref_point[0][1]:ref_point[1][1], ref_point[0][0]:ref_point[1][0]]
#     cv2.imshow("crop_img", crop_img)
#     cv2.imwrite(os.path.join("cropped_image.png"), crop_img)
#     cv2.waitKey(0)      
# cv2.destroyAllWindows()

        
import cv2
import numpy as np
import os

ref_point = []
crop = False

def shape_selection(event, x, y, flags, param):
    global ref_point, crop, image
    if event == cv2.EVENT_LBUTTONDOWN:
        ref_point = [(x, y)]
    elif event == cv2.EVENT_LBUTTONUP:
        ref_point.append((x, y))
        cv2.rectangle(image, ref_point[0], ref_point[1], (0, 255, 0), 2)
        cv2.imshow("image", image)

# ✅ load the image directly here
image_path = "subject_one.png"   # change this to your image filename
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load {image_path}")
    exit()

clone = image.copy()
cv2.namedWindow("image")
cv2.setMouseCallback("image", shape_selection)

while True:
    cv2.imshow("image", image)
    key = cv2.waitKey(1) & 0xFF

    if key == ord("r"):  # reset
        image = clone.copy()
    elif key == ord("c"):  # confirm crop
        break

if len(ref_point) == 2:
    x1, y1 = ref_point[0]
    x2, y2 = ref_point[1]

    # handle both drag directions
    x_start, x_end = min(x1, x2), max(x1, x2)
    y_start, y_end = min(y1, y2), max(y1, y2)

    crop_img = clone[y_start:y_end, x_start:x_end]

    cv2.imshow("crop_img", crop_img)
    cv2.imwrite("cropped_image.png", crop_img)
    print("✅ Cropped image saved as cropped_image.png")
    cv2.waitKey(0)

cv2.destroyAllWindows()
