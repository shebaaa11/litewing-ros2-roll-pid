# step_node.py - Team 3. The same roll steps for every run. Start it once for each run.
import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Float32MultiArray
from geometry_msgs.msg import Vector3


class Step(Node):
    def __init__(self):
        super().__init__('step_node')
        # SECTION 1: parameters: step_deg (5.0), hold_s (2.0), rig_thrust (float), path ('A' or 'B')
        # SECTION 2: publishers /setpoint and /measured (Float32)
        #            Path A: also /drone/cmd (Float32MultiArray)
        #            Path B: also /pilot/thrust (Float32)   (pid_node sends /drone/cmd)
        # SECTION 3: subscriber /drone/imu (Vector3): publish x (the roll) on /measured
        # SECTION 4: self.t0 = time.monotonic(); a 20 Hz timer that calls self.tick
        pass

    def tick(self):
        # SECTION 5: the plan, by the time since t0 (hold_s = 2.0):
        #   0-2 s: 0 deg | 2-4 s: +step_deg | 4-6 s: 0 | 6-8 s: -step_deg | 8-10 s: 0
        #   after 10 s: send thrust 0 for 0.5 s, then stop the node (raise SystemExit)
        # SECTION 6: publish /setpoint = the roll target
        #   Path A: publish /drone/cmd [target, 0.0, 0.0, rig_thrust]
        #   Path B: publish /pilot/thrust = rig_thrust
        pass


def main():
    rclpy.init()
    node = Step()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
