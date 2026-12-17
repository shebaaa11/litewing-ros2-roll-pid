# Team <n>: <project name>
AT Bots Winter Internship 2026 · Batch 1 · Drone + ROS 2 + PID

## Goal
<One sentence: what our PID controls, and how we measure it.>

## Team
| Name | Role |
|------|------|

## ROS 2 graph
![rqt_graph](docs/rqt_graph.png)

## How to run
    cd ~/drone_ws && colcon build --symlink-install && source install/setup.bash
    ros2 launch drone_ros team_launch.py
    ros2 run drone_ros safety_node        # in its own terminal

## Results
![before and after](docs/graph.png)

| Run | kp | ki | kd | Overshoot % | Settling (s) | Steady error |
|-----|----|----|----|-------------|--------------|--------------|

Best gains: kp = , ki = , kd = . Why:

## Safety
Tether, below 1 m, thrust limit, stop key, one drone in the air, mentor present.

## What we learned
-
