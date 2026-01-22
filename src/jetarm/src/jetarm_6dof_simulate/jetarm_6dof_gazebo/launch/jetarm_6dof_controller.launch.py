from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution
import os


def generate_launch_description():
    # Get package share directory
    pkg_share = FindPackageShare('jetarm_6dof_gazebo')
    config_file = PathJoinSubstitution([
        pkg_share,
        'config',
        'jetarm_6dof_controller.yaml'
    ])

    # Controller spawner node
    controller_spawner_node = Node(
        package='controller_manager',
        executable='spawner',
        name='controller_spawner',
        namespace='jetarm',
        output='screen',
        arguments=[
            'joint_state_controller',
            'joint1_position_controller',
            'joint2_position_controller',
            'joint3_position_controller',
            'joint4_position_controller',
            'joint5_position_controller',
            'r_joint_position_controller'
        ]
    )

    # Robot state publisher node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        remappings=[('/joint_states', '/jetarm/joint_states')]
    )

    return LaunchDescription([
        controller_spawner_node,
        robot_state_publisher_node
    ])
