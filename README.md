# LiteWing ROS 2 Roll Stability and PID Tuning

## Project Overview

This repository contains the ROS 2 workspace for the LiteWing drone stability project, developed as part of the AT Bots Winter Internship 2026.

The project focuses on drone roll stability, PID control, step-response testing, and experimental data logging.

The workspace contains ROS 2 Python packages for implementing control nodes, configuring PID parameters, running test sequences, and supporting analysis.

## Development Environment

- Operating System: Ubuntu 22.04.5 LTS
- ROS 2 Distribution: Humble
- Build System: colcon
- Programming Language: Python
- Version Control: Git and GitHub

## Workspace Structure

```text
drone_ws/
├── .gitignore
├── README.md
├── logs/
│   └── ros2_packages.txt
└── src/
    ├── drone_ros/
    │   ├── config/
    │   │   ├── params.yaml
    │   │   ├── params_team1.yaml
    │   │   ├── params_team2.yaml
    │   │   └── params_team3.yaml
    │   ├── drone_ros/
    │   │   ├── gesture_node.py
    │   │   ├── logger_node.py
    │   │   ├── marker_node.py
    │   │   ├── pid_node.py
    │   │   ├── step_node.py
    │   │   └── tune_node.py
    │   ├── launch/
    │   │   └── team_launch.py
    │   ├── notes/
    │   ├── tools/
    │   ├── package.xml
    │   ├── setup.py
    │   └── setup.cfg
    │
    └── stability_lab/
        ├── stability_lab/
        │   └── step_node.py
        ├── test/
        ├── package.xml
        ├── setup.py
        └── LICENSE
```

## ROS 2 Packages

### 1. drone_ros

Contains the main drone control and testing nodes:

- `pid_node.py`: PID controller.
- `step_node.py`: Step-response testing.
- `tune_node.py`: PID tuning support.
- `logger_node.py`: Experimental data logging.
- `marker_node.py`: Marker-related processing.
- `gesture_node.py`: Gesture-related processing.

### 2. stability_lab

Contains a separate ROS 2 package with a step-testing node and associated tests.

## Dependencies

The packages declare dependencies including:

- rclpy
- std_msgs
- sensor_msgs

Additional dependencies may be required depending on the node being used.

## Setup Instructions

### Clone the repository

```bash
git clone https://github.com/shebaaa11/litewing-ros2-roll-pid.git


cd litewing-ros2-roll-pid
```

### Build the workspace

```bash
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

### Verify installed packages

```bash
ros2 pkg list | grep -E 'drone_ros|stability_lab'
```

### Available executables

The `drone_ros` package provides:

```bash
ros2 pkg executables drone_ros
```

Expected executables:
- pid_node
- logger_node
- step_node
- tune_node

The `stability_lab` package provides:

```bash
ros2 pkg executables stability_lab
```

### Team Collaboration

Team members should:

1. Clone the repository.
2. Create a separate branch for their work.
3. Commit changes with meaningful messages.
4. Push their branch to GitHub.
5. Open a Pull Request for review before merging into main.

Avoid committing generated build files, installation files, logs, or credentials.

### Project Status

- Original ROS 2 workspace uploaded.
- Both ROS 2 packages build successfully.
- Four drone_ros executables registered.
- stability_lab step_node registered.
- PID tuning and stability testing development is ongoing.

### Baseline Version

The `baseline-v1` Git tag preserves the original uploaded workspace.

### Safety

This repository contains development and testing software. Verify all configurations and test procedures before using them with physical drone hardware.
