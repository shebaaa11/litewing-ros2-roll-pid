# logger_node.py - records /setpoint and /measured in ~/drone_runs/<run>.csv, 20 times a second.
# Use: ros2 run drone_ros logger_node --ros-args -p run:=run3_kp300_kd30
import csv
import os
import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Logger(Node):
    def __init__(self):
        super().__init__('logger_node')
        self.declare_parameter('run', 'test')
        folder = os.path.expanduser('~/drone_runs')
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, self.get_parameter('run').value + '.csv')
        self.file = open(path, 'w', newline='')
        self.writer = csv.writer(self.file)
        self.writer.writerow(['t', 'setpoint', 'measured'])
        self.sp = None
        self.me = None
        self.t0 = time.monotonic()
        self.create_subscription(Float32, '/setpoint', self.on_sp, 10)
        self.create_subscription(Float32, '/measured', self.on_me, 10)
        self.create_timer(0.05, self.tick)
        self.get_logger().info(f'recording to {path} - press Ctrl+C to stop')

    def on_sp(self, msg):
        self.sp = msg.data

    def on_me(self, msg):
        self.me = msg.data

    def tick(self):
        if self.sp is not None and self.me is not None:
            self.writer.writerow([round(time.monotonic() - self.t0, 3), self.sp, self.me])
            self.file.flush()


def main():
    rclpy.init()
    node = Logger()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.file.close()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
