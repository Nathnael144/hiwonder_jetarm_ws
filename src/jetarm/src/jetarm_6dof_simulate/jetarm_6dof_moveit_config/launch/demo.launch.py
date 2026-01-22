from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, Command, PathJoinSubstitution, FindExecutable
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
import os


def generate_launch_description():
    # Declare arguments
    pipeline_arg = DeclareLaunchArgument(
        'pipeline',
        default_value='ompl',
        description='Planning pipeline to use'
    )
    
    db_arg = DeclareLaunchArgument(
        'db',
        default_value='false',
        description='Start database'
    )
    
    db_path_arg = DeclareLaunchArgument(
        'db_path',
        default_value=PathJoinSubstitution([
            FindPackageShare('jetarm_6dof_moveit_config'),
            'default_warehouse_mongo_db'
        ]),
        description='Database path'
    )
    
    debug_arg = DeclareLaunchArgument(
        'debug',
        default_value='false',
        description='Debug mode'
    )
    
    load_robot_description_arg = DeclareLaunchArgument(
        'load_robot_description',
        default_value='true',
        description='Load robot description'
    )
    
    fake_execution_type_arg = DeclareLaunchArgument(
        'fake_execution_type',
        default_value='interpolate',
        description='Fake execution type'
    )
    
    use_gui_arg = DeclareLaunchArgument(
        'use_gui',
        default_value='false',
        description='Use joint state publisher GUI'
    )
    
    use_rviz_arg = DeclareLaunchArgument(
        'use_rviz',
        default_value='true',
        description='Launch RViz'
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

    # Robot description
    robot_description_content = Command([
        FindExecutable(name='xacro'),
        ' ',
        urdf_file
    ])
    
    robot_description = {'robot_description': robot_description_content}

    # Joint state publisher (without GUI)
    joint_state_publisher_node = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen',
        condition=UnlessCondition(LaunchConfiguration('use_gui')),
        parameters=[{
            'source_list': ['move_group/fake_controller_joint_states']
        }]
    )

    # Joint state publisher GUI
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        output='screen',
        condition=IfCondition(LaunchConfiguration('use_gui')),
        parameters=[{
            'source_list': ['move_group/fake_controller_joint_states']
        }]
    )

    # Robot state publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    # Move group launch (will need to be converted separately)
    # For now, we'll include it if it exists as a Python launch file
    # Otherwise, we'll need to convert move_group.launch first
    
    # RViz launch
    rviz_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                moveit_config_pkg,
                'launch',
                'moveit_rviz.launch.py'
            ])
        ]),
        condition=IfCondition(LaunchConfiguration('use_rviz')),
        launch_arguments={
            'rviz_config': PathJoinSubstitution([
                moveit_config_pkg,
                'launch',
                'moveit.rviz'
            ]),
            'debug': LaunchConfiguration('debug')
        }.items()
    )

    return LaunchDescription([
        pipeline_arg,
        db_arg,
        db_path_arg,
        debug_arg,
        load_robot_description_arg,
        fake_execution_type_arg,
        use_gui_arg,
        use_rviz_arg,
        joint_state_publisher_node,
        joint_state_publisher_gui_node,
        robot_state_publisher_node,
        rviz_launch,
    ])
