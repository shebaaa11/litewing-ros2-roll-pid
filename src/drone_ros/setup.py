import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'drone_ros'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Team 3',
    maintainer_email='you@example.com',
    description='Drone ROS 2 PID stability lab',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'pid_node = drone_ros.pid_node:main',
            'logger_node = drone_ros.logger_node:main',
            'step_node = drone_ros.step_node:main',   # Team 3 only
            'tune_node = drone_ros.tune_node:main',   # Team 3 only
        ],
    },
)
