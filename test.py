from djitellopy import Tello
import time

"""
Title: Test drone
Description: Program for testing the connection and status of the drone
Date: 05-06-2024 [dd/mm/yyyy]
"""

# Initialize Tello drone
tello = Tello()
tello.connect()

# Check battery level
battery_level = tello.get_battery()
print(f"Battery level: {battery_level}%")

# Test basic commands
try:
    # Takeoff
    print("Taking off...")
    tello.takeoff()
    time.sleep(5)
    
    # Move up
    print("Moving up...")
    tello.move_up(50)
    time.sleep(5)
    
    # Land
    print("Landing...")
    tello.land()
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    tello.end()
