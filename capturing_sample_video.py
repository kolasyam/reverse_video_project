import cv2
import time

# Initialize webcam (0 = default camera)
cap = cv2.VideoCapture(0)

# Check if camera opened successfully
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# Get the default resolutions of the frame
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))

# Define the codec and create VideoWriter object
# 'mp4v' works well for saving .mp4 files
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('sample.mp4', fourcc, 20.0, (frame_width, frame_height))

print("Recording started...")

# Record for 10 seconds
start_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture frame.")
        break

    # Write the frame to the file
    out.write(frame)

    # Show the live video
    cv2.imshow('Recording...', frame)

    # Stop after 10 seconds or if 'q' is pressed
    if time.time() - start_time > 10 or cv2.waitKey(1) & 0xFF == ord('q'):
        break

print("Recording finished. Video saved as simple.mp4")

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()
