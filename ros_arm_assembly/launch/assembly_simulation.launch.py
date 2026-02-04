import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import Command, FindExecutable, PathJoinSubstring
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Package paths
    pkg_share = FindPackageShare(package='ros_arm_assembly').find('ros_arm_assembly')
    
    # Paths to files
    robot_description_content = Command([
        PathJoinSubstring([FindExecutable(name='xacro'), 'xacro']),
        ' ',
        PathJoinSubstring([pkg_share, 'urdf', 'so101_arm_ros.urdf.xacro'])
    ])
    
    robot_description = {'robot_description': robot_description_content}
    
    # Gazebo launch
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstring([FindPackageShare('gazebo_ros'), 'launch', 'gazebo.launch.py'])
        ]),
        launch_arguments={'world': PathJoinSubstring([pkg_share, 'worlds', 'electronics_assembly.sdf'])}.items()
    )
    
    # Robot state publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )
    
    # Spawn robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'so101_arm',
                   '-topic', 'robot_description',
                   '-x', '0', '-y', '0', '-z', '0'],
        output='screen'
    )
    
    # Load controllers
    load_joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen'
    )
    
    load_arm_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['arm_controller'],
        output='screen'
    )
    
    load_gripper_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['gripper_controller'],
        output='screen'
    )
    
    # RViz for visualization
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', PathJoinSubstring([pkg_share, 'config', 'assembly_view.rviz'])]
    )
    
    return LaunchDescription([
        gazebo_launch,
        robot_state_publisher_node,
        spawn_entity,
        load_joint_state_broadcaster,
        load_arm_controller,
        load_gripper_controller,
        rviz_node
    ])