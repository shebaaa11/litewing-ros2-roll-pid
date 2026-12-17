import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class StepNode(Node):

    def __init__(self):
        super().__init__('team3_step_node')

        self.publisher = self.create_publisher(
            Float32,
            '/team3/roll_setpoint_deg',
            10
        )

        self.steps = [0.0, 5.0, -5.0, 0.0]
        self.step_duration = 2.0
        self.start_time = self.get_clock().now()
        self.timer = self.create_timer(0.1, self.publish_step)

        self.get_logger().info('Team 3 Roll Step Test Started')

    def publish_step(self):

        elapsed = (
            self.get_clock().now() - self.start_time
        ).nanoseconds / 1e9

        index = int(elapsed // self.step_duration)

        if index >= len(self.steps):
            self.publisher.publish(Float32(data=0.0))
            self.get_logger().info('Test completed. Roll target = 0')
            self.timer.cancel()
            return

        target = self.steps[index]

        msg = Float32()
        msg.data = float(target)

        self.publisher.publish(msg)

        self.get_logger().info(
            f'Time: {elapsed:.1f}s | Target Roll: {target} degrees'
        )


def main(args=None):
    rclpy.init(args=args)
    node = StepNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
