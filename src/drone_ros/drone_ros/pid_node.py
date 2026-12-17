# pid_node.py - ONE PID controller for every team. The gains are ROS 2 parameters.
import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool, Float32MultiArray


class PID(Node):
    def __init__(self):
        super().__init__('pid_node')
        # SECTION 1: parameters (write every number with a decimal point: 200.0, not 200)
        for name, value in [('kp', 0.0), ('ki', 0.0), ('kd', 0.0), ('base', 0.0),
                            ('out_min', 0.0), ('out_max', 0.0), ('i_limit', 0.0),
                            ('direction', 1.0), ('timeout', 0.5)]:
            self.declare_parameter(name, value)
        self.declare_parameter('channel', 'thrust')        # 'thrust', 'yawrate' or 'roll'
        # SECTION 2: subscribers /setpoint, /measured, /pilot/thrust (Float32) and /drone/stop (Bool).
        #            Keep the last value of each, and the time it came: time.monotonic()
        # SECTION 3: publisher /drone/cmd (Float32MultiArray: roll, pitch, yawrate, thrust)
        # SECTION 4: a 20 Hz timer that calls self.tick
        self.integral = 0.0
        self.d_filt = 0.0
        self.last_meas = None
        self.last_time = None

    def tick(self):
        # SECTION 5: read the parameters every tick, so 'ros2 param set' works at once:
        #            kp = self.get_parameter('kp').value   (and all the others)
        # SECTION 6: NOT FLYING -> reset (integral = 0, last_meas = None), publish [0, 0, 0, 0], return.
        #            Not flying = no setpoint yet, or stop is True, or setpoint <= 0 (channel thrust),
        #            or /pilot/thrust is 0 or missing (channel yawrate or roll).
        # SECTION 7: /measured is older than 'timeout' -> make the output smaller each tick,
        #            to 0 in about 1 s (a soft landing), return
        # SECTION 8: the PID (the box below), then the output limits
        # SECTION 9: put 'out' in the correct place in /drone/cmd and publish:
        #            thrust:  [0, 0, 0, out]
        #            yawrate: [0, 0, out, pilot_thrust]
        #            roll:    [out, 0, 0, pilot_thrust]
        pass


def main():
    rclpy.init()
    node = PID()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
