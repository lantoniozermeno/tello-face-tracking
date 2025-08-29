# Tello Drone Face Tracking

This project implements autonomous control of a **DJI Tello** drone using **computer vision** to track faces in real time. It is built with [djitellopy](https://github.com/damiafuentes/DJITelloPy), [OpenCV](https://opencv.org/), and [MediaPipe](https://developers.google.com/mediapipe).

It includes two main programs:
- **`test.py`** → To verify the drone connection and execute basic commands (takeoff, move, land).  
- **`face_follow.py`** → To detect faces and control the drone’s movement with a proportional controller (P Controller), keeping the face centered in the frame.

---

## Project Structure

```
.
├── face_follow.py   # Main script for face tracking
├── test.py          # Test script for connection and basic commands
└── README.md        # Project documentation
```

---

## Requirements

- Python 3.8+
- Libraries:
  ```bash
  pip install djitellopy opencv-python mediapipe numpy
  ```
- A **DJI Tello** drone with sufficient battery.

---

## Usage

### 1. Test the drone connection
Run the test script:
```bash
python test.py
```
This program:
- Connects to the Tello.
- Displays the battery level.
- Performs a takeoff, moves up a few centimeters, and lands automatically.

### 2. Face tracking
Run the vision script:
```bash
python face_follow.py
```
This program:
- Automatically takes off the drone.
- Activates the video stream.
- Detects faces in real time using **MediaPipe**.
- Adjusts the drone’s position (lateral and vertical) to keep the face centered.
- Automatically lands if it exceeds a maximum safety height.
- You can press **Q** to land manually and close the window.

---

## Safety Controls
- The program lands and stops if:
  - `q` is pressed.
  - The maximum configured height is exceeded.
- Velocity commands are limited between `-35` and `+35` to avoid abrupt movements.

---

## Adjustable Parameters

In `face_follow.py` you can modify:
- **`CLOSE_PROXIMITY_THRESHOLD`** → Face size threshold to activate tracking.  
- **`MAX_HEIGHT`** → Maximum height in cm before stopping or landing.  
- **`Kp_x` and `Kp_y`** → Proportional controller gains.  
- **`MAX_VELOCITY`** → Maximum allowed velocity.  

---

## Warning
This code controls a real drone.  
Use it in a safe and spacious environment, preferably indoors without obstacles or people around.
