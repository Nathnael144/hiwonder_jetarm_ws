from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare arguments
    debug_arg = DeclareLaunchArgument(
        'debug',
        default_value='false',
        description='Debug mode'
    )
    
    rviz_config_arg = DeclareLaunchArgument(
        'rviz_config',
        default_value='',
        description='Path to RViz config file'
    )

    # Get package share directory
    moveit_config_pkg = FindPackageShare('jetarm_6dof_moveit_config')
    
    # Default RViz config path
    default_rviz_config = PathJoinSubstitution([
        moveit_config_pkg,
        'launch',
        'moveit.rviz'
    ])

    # RViz node - if rviz_config is provided, use it; otherwise use default
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', default_rviz_config]
    )

    return LaunchDescription([
        debug_arg,
        rviz_config_arg,
        rviz_node
    ])
