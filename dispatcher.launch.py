from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='agv_warehouse_sim',
            executable='agv_warehouse_sim_node',
            name='agv_dispatcher',
            output='screen',
        )
    ])
