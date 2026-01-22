from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, Command
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os


def generate_launch_description():
    # Declare arguments
    gui_arg = DeclareLaunchArgument('gui', default_value='true')
    debug_arg = DeclareLaunchArgument('debug', default_value='false')
    paused_arg = DeclareLaunchArgument('paused', default_value='false')
    headless_arg = DeclareLaunchArgument('headless', default_value='false')
    use_sim_time_arg = DeclareLaunchArgument('use_sim_time', default_value='true')

    # Get package share directories
    gazebo_ros_pkg = FindPackageShare('gazebo_ros')
    jetarm_gazebo_pkg = FindPackageShare('jetarm_6dof_gazebo')
    jetarm_description_pkg = FindPackageShare('jetarm_6dof_description')

    # World file path
    world_file = PathJoinSubstitution([
        jetarm_gazebo_pkg,
        'worlds',
        'jetarm_6dof.world'
    ])

    # URDF file path
    urdf_file = PathJoinSubstitution([
        jetarm_description_pkg,
        'urdf',
        'jetarm_6dof_robot.urdf.xacro'
    ])

    # Include Gazebo empty world launch
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([gazebo_ros_pkg, 'launch', 'gazebo.launch.py'])
        ]),
        launch_arguments={
            'world': world_file,
            'gui': LaunchConfiguration('gui'),
            'pause': LaunchConfiguration('paused'),
            'verbose': LaunchConfiguration('debug'),
        }.items()
    )

    # Robot description parameter
    robot_description_content = Command(['xacro ', urdf_file])
    
    # Robot state publisher node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description_content,
            'use_sim_time': LaunchConfiguration('use_sim_time')
        }]
    )

    # Spawn robot in Gazebo
    spawn_entity_node = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        name='urdf_spawner',
        output='screen',
        arguments=['-entity', 'jetarm', '-topic', 'robot_description']
    )

    # Include controller launch
    controller_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([jetarm_gazebo_pkg, 'launch', 'jetarm_6dof_controller.launch.py'])
        ])
    )

    return LaunchDescription([
        gui_arg,
        debug_arg,
        paused_arg,
        headless_arg,
        use_sim_time_arg,
        gazebo_launch,
        robot_state_publisher_node,
        spawn_entity_node,
        controller_launch
    ])
