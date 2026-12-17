from setuptools import find_packages, setup

package_name = 'stability_lab'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hp',
    maintainer_email='sheba110507@gmail.com',
    description='Team 3 PID Roll Stability Lab',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'step_node = stability_lab.step_node:main',
        ],
    },
)
