import cv2

# Open video file
cap = cv2.VideoCapture(".trashed-1771263118-VID-20260117-WA0004.mp4")  # Replace with your video file

# Check if video opened successfully
if not cap.isOpened():
    print("Error: Cannot open video")
    exit()

# Read and display video frames
while True:
    ret, frame = cap.read()
    if not ret:
        print("End of video")
        break

    # Show frame
    cv2.imshow("Video Player", frame)

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release and close
cap.release()
cv2.destroyAllWindows()