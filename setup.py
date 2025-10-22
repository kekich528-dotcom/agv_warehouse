
from setuptools import setup
package_name = 'agv_warehouse_sim'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/dispatcher.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='Minimal ROS 2 example package',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'agv_warehouse_sim_node = agv_warehouse_sim.dispatcher:main',
        ],
    },
)
