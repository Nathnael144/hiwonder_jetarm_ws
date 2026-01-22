from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
import os


def generate_launch_description():
    # Declare arguments
    load_robot_description_arg = DeclareLaunchArgument(
        'load_robot_description',
        default_value='false',
        description='Load robot description'
    )
    robot_description_arg = DeclareLaunchArgument(
        'robot_description',
        default_value='robot_description',
        description='Robot description parameter name'
    )

    # Get package share directories
    moveit_config_pkg = FindPackageShare('jetarm_6dof_moveit_config')
    description_pkg = FindPackageShare('jetarm_6dof_description')

    # URDF file path
    urdf_file = PathJoinSubstitution([
        description_pkg,
        'urdf',
        'jetarm_6dof_robot.urdf.xacro'
    ])

    # SRDF file path
    srdf_file = PathJoinSubstitution([
        moveit_config_pkg,
        'config',
        'jetarm_6dof.srdf'
    ])

    # Joint limits file path
    joint_limits_file = PathJoinSubstitution([
        moveit_config_pkg,
        'config',
        'joint_limits.yaml'
    ])

    # Cartesian limits file path
    cartesian_limits_file = PathJoinSubstitution([
        moveit_config_pkg,
        'config',
        'cartesian_limits.yaml'
    ])

    # Kinematics file path
    kinematics_file = PathJoinSubstitution([
        moveit_config_pkg,
        'config',
        'kinematics.yaml'
    ])

    # Robot description parameter
    robot_description_content = Command([
        'xacro ',
        urdf_file
    ])

    # Robot description node (conditional)
    robot_description_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        condition=IfCondition(LaunchConfiguration('load_robot_description')),
        parameters=[{
            LaunchConfiguration('robot_description'): robot_description_content
        }]
    )

    return LaunchDescription([
        load_robot_description_arg,
        robot_description_arg,
        robot_description_node,
    ])
