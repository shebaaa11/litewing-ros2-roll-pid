# launch/team_launch.py - starts the bridge, your team nodes and pid_node.
# safety_node is NOT here: run it in its own terminal, because it reads the keyboard.
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

TEAM_NODES = ['marker_node']          # Team 1
# TEAM_NODES = ['gesture_node']       # Team 2
# TEAM_NODES = ['tune_node']          # Team 3, Path A  (start step_node by hand for each run)
# TEAM_NODES = []                     # Team 3, Path B  (start step_node by hand for each run)
USE_PID = True                        # Team 3, Path A: False


def generate_launch_description():
    cfg = os.path.join(get_package_share_directory('drone_ros'), 'config', 'params.yaml')
    nodes = [Node(package='drone_ros', executable='drone_bridge', output='screen')]
    for name in TEAM_NODES:
        nodes.append(Node(package='drone_ros', executable=name, output='screen', parameters=[cfg]))
    if USE_PID:
        nodes.append(Node(package='drone_ros', executable='pid_node', output='screen', parameters=[cfg]))
    return LaunchDescription(nodes)
