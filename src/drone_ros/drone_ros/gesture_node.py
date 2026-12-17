# gesture_node.py - Team 2. Reads hand signs, sets the target heading and the take-off thrust.
import math
import os
import time
import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_tasks
from mediapipe.tasks.python import vision
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String
from geometry_msgs.msg import Vector3

MODEL = os.path.expanduser('~/drone_models/hand_landmarker.task')


class Gesture(Node):
    def __init__(self):
        super().__init__('gesture_node')
        # SECTION 1: the camera and the hand model (MediaPipe Tasks API):
        #   self.cap = cv2.VideoCapture(0)
        #   opts = vision.HandLandmarkerOptions(
        #       base_options=mp_tasks.BaseOptions(model_asset_path=MODEL),
        #       running_mode=vision.RunningMode.VIDEO, num_hands=1)
        #   self.hands = vision.HandLandmarker.create_from_options(opts)
        # SECTION 2: parameters (floats): takeoff_thrust, turn_deg (45.0), hold_frames (10.0)
        # SECTION 3: publishers /setpoint, /measured, /pilot/thrust (Float32), /pilot/gesture (String)
        # SECTION 4: subscriber /drone/imu (Vector3). The yaw is in z.
        #            Unwrap it (box below), keep it in self.yaw, publish it on /measured
        # SECTION 5: a 20 Hz timer that calls self.tick
        pass

    def tick(self):
        # SECTION 6: ok, frame = self.cap.read(); frame = cv2.flip(frame, 1)   (a mirror view)
        #   rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        #   img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        #   res = self.hands.detect_for_video(img, int(time.monotonic() * 1000))
        #   if res.hand_landmarks: lm = res.hand_landmarks[0]   (21 points, x and y from 0 to 1)
        # SECTION 7: classify: OPEN, FIST, LEFT, RIGHT or NONE (box below)
        # SECTION 8: act ONCE when a NEW gesture stays the same for hold_frames ticks (0.5 s):
        #   OPEN:  target = self.yaw (now); thrust goes up to takeoff_thrust in 1.5 s
        #   FIST:  thrust goes down to 0 in 1.5 s
        #   LEFT:  target += turn_deg        RIGHT: target -= turn_deg   (do the sign test)
        #   No hand: keep the last target and thrust.
        # SECTION 9: publish /setpoint (target), /pilot/thrust (the ramped thrust), /pilot/gesture;
        #            write the gesture on the frame; cv2.imshow('hand', frame); cv2.waitKey(1)
        pass


def main():
    rclpy.init()
    node = Gesture()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
