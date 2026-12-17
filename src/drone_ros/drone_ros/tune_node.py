import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from std_msgs.msg import String

NAMES = {
    'roll_kp': 'pid_attitude.roll_kp',
    'roll_ki': 'pid_attitude.roll_ki',
    'roll_kd': 'pid_attitude.roll_kd'
}


class Tune(Node):

    def __init__(self):
        super().__init__('tune_node')

        # Original gains from cfclient
        self.declare_parameter('roll_kp', 5.3)
        self.declare_parameter('roll_ki', 2.5)
        self.declare_parameter('roll_kd', 0.0)

        # Publisher
        self.publisher = self.create_publisher(
            String,
            '/drone/set_param',
            10
        )

        # Parameter callback
        self.add_on_set_parameters_callback(
            self.changed
        )

        self.get_logger().info('Team 3 Tune Node Started')

    def changed(self, params):

        for p in params:

            if p.name in NAMES:

                msg = String()
                msg.data = f'{NAMES[p.name]} {float(p.value)}'

                self.publisher.publish(msg)

                self.get_logger().info(
                    f'Setting {msg.data}'
                )

        return SetParametersResult(successful=True)


def main():

    rclpy.init()

    node = Tune()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
