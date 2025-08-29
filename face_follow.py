import cv2
import numpy as np
from djitellopy import Tello
import mediapipe as mp
import time

# Initialize Tello drone
tello = Tello()
tello.connect()
tello.streamon()

# Initialize Mediapipe face detection
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils
face_detection = mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.8)

def get_face_center(face):
    bbox = face.location_data.relative_bounding_box
    x_center = bbox.xmin + bbox.width / 2
    y_center = bbox.ymin + bbox.height / 2
    return x_center, y_center

def get_face_size(face):
    bbox = face.location_data.relative_bounding_box
    return bbox.width * bbox.height

# Close proximity threshold
CLOSE_PROXIMITY_THRESHOLD = 0.07  # Adjust this threshold based on your requirement

# Maximum height in cm
MAX_HEIGHT = 190  # Adjust this value based on your requirement

# P controller gains
Kp_x = 0.06
Kp_y = 0.3

# Maximum velocity
MAX_VELOCITY = 35

def clamp100(x):
    return max(-35, min(35, x))

# take off -----------------------------------------------------------------------------
tello.takeoff()

while True:
    # Capture frame from drone
    frame = tello.get_frame_read().frame
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_detection.process(frame_rgb)

    if results.detections:
        for face in results.detections:
            # Face detection results
            mp_drawing.draw_detection(frame_rgb, face)

            # Center and size of the face
            x_center, y_center = get_face_center(face)
            face_size = get_face_size(face)

            # Check if the face is in close proximity
            if face_size > CLOSE_PROXIMITY_THRESHOLD:
                # Face indicator
                cv2.circle(frame_rgb, (int(x_center * frame_rgb.shape[1]), int(y_center * frame_rgb.shape[0])), 10, (0, 255, 0), -1)

                frame_center_x = frame_rgb.shape[1] / 2
                frame_center_y = frame_rgb.shape[0] / 2

                move_x = (x_center * frame_rgb.shape[1]) - frame_center_x
                move_y = (y_center * frame_rgb.shape[0]) - frame_center_y

                # P controller to calculate velocities
                velocity_x = clamp100(int(Kp_x * move_x))
                velocity_y = clamp100(int(Kp_y * move_y))

                current_height = tello.get_height()

                # Adjust vertical velocity if above the maximum height
                if current_height > MAX_HEIGHT and velocity_x > 0:
                    velocity_x = 0
                    print(f"Max height reached: {current_height} cm")
                
                if current_height > MAX_HEIGHT+20 and velocity_x > 0:
                    velocity_x = 0 
                    print(f"Max height reached: {current_height} cm")
                    tello.land() #-----------------------------------------------------------------------
                    tello.streamoff()
                    tello.end()
                    cv2.destroyAllWindows()



                # Debug statements
                print(f"Face Size: {face_size}")
                print(f"Move X: {move_x}, Move Y: {move_y}")
                print(f"Velocity X: {velocity_x}, Velocity Y: {velocity_y}")

                # Control information on the frame
                cv2.putText(frame_rgb, f"Velocity X: {velocity_x}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                cv2.putText(frame_rgb, f"Velocity Y: {velocity_y}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

                velocity_x_int = int(velocity_x)
                velocity_y_int = -int(velocity_y)
                
                # Sends RC control command to the drone
                tello.send_rc_control(velocity_x_int, 0, velocity_y_int, 0)
                
                
            else:
                # Indicator for face out of close proximity
                cv2.circle(frame_rgb, (int(x_center * frame_rgb.shape[1]), int(y_center * frame_rgb.shape[0])), 10, (255, 0, 0), -1)
                velocity_x = 0
                velocity_y = 0
                tello.send_rc_control(0, 0, 0, 0)
                print(f"Face Size (not close): {face_size}")

    # Shows the video feed with detection results
    cv2.imshow('Tello Face Tracking', frame_rgb)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        tello.land()
        tello.streamoff()
        tello.end()
        cv2.destroyAllWindows()
        break

    # delay to avoid overloading
    time.sleep(0.1)