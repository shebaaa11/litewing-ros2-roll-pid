# marker_node.py - Team 1. Finds the coloured marker on the drone and publishes the height (cm) on /measured.
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Marker(Node):
    def __init__(self):
        super().__init__('marker_node')
        # SECTION 1: parameters (floats): camera index 0, colour range for orange:
        #            low (h 5.0, s 120.0, v 120.0), high (h 20.0, s 255.0, v 255.0),
        #            y_floor and y_ref (pixels, from the calibration), ref_cm (30.0)
        # SECTION 2: self.cap = cv2.VideoCapture(camera); set the size to 640 x 480
        #            (cv2.CAP_PROP_FRAME_WIDTH, cv2.CAP_PROP_FRAME_HEIGHT)
        # SECTION 3: publisher /measured (Float32)
        # SECTION 4: a 30 Hz timer that calls self.tick
        pass

    def tick(self):
        # SECTION 5: ok, frame = self.cap.read()
        #            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        #            mask = cv2.inRange(hsv, np.array(low), np.array(high))
        # SECTION 6: contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        #            use the biggest one (cv2.contourArea); ignore it if the area is less than 50
        # SECTION 7: centre: m = cv2.moments(c); cy = m['m01'] / m['m00']
        #            height_cm = (y_floor - cy) * ref_cm / (y_floor - y_ref)  -> publish on /measured
        #            No marker: publish nothing. pid_node lands the drone after 'timeout'.
        # SECTION 8: draw a circle on the marker and write the height on the frame, then
        #            cv2.imshow('camera', frame); cv2.imshow('mask', mask); cv2.waitKey(1)
        pass


def main():
    rclpy.init()
    node = Marker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
