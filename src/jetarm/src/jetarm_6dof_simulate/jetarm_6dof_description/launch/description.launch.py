from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command, FindExecutable, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
import os


def generate_launch_description():
    # Declare arguments
    camera_type_arg = DeclareLaunchArgument(
        'camera_type',
        default_value=os.environ.get('CAMERA_TYPE', 'USB_CAM'),
        description='Camera type'
    )

    # Get package share directory
    pkg_share = FindPackageShare('jetarm_6dof_description')
    
    # URDF file path
    urdf_file = PathJoinSubstitution([
        pkg_share,
        'urdf',
        'jetarm_6dof_robot.urdf.xacro'
    ])

    # Robot description
    robot_description_content = Command([
        FindExecutable(name='xacro'),
        ' ',
        urdf_file,
        ' camera_type:=',
        LaunchConfiguration('camera_type')
    ])

    robot_description = {'robot_description': robot_description_content}

    # Robot state publisher node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    return LaunchDescription([
        camera_type_arg,
        robot_state_publisher_node
    ])
