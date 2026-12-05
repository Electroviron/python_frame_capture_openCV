import cv2

# create a video capture object...
cap = cv2.VideoCapture(0)

# check if camera permission is granted...
if not cap.isOpened():
    print("Error, could not open camera...")
    exit()

# capture video frame...
status, frame = cap.read()

# check whether capture was successful...
if status:
    #display captured frame...
    cv2.imshow("captured image",frame)

    # frame captured successfully...

    # wait for a key to be pressed
    cv2.waitKey(0)

else:
    print("failed to capture video frame... ")

# release camera resources...
cap.release()

# terminate code... (close openCV windows...)
cv2.destroyAllWindows()