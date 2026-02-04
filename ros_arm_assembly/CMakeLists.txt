cmake_minimum_required(VERSION 3.8)
project(ros_arm_assembly)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(trajectory_msgs REQUIRED)
find_package(control_msgs REQUIRED)
find_package(robot_state_publisher REQUIRED)
find_package(joint_state_publisher REQUIRED)
find_package(controller_manager REQUIRED)
find_package(ros2_control REQUIRED)
find_package(ros2_controllers REQUIRED)
find_package(gazebo_ros REQUIRED)
find_package(xacro REQUIRED)
find_package(urdf REQUIRED)

# Add executables
add_executable(arm_controller src/arm_controller.cpp)
ament_target_dependencies(arm_controller rclcpp geometry_msgs sensor_msgs trajectory_msgs control_msgs)

add_executable(assembly_planner src/assembly_planner.cpp)
ament_target_dependencies(assembly_planner rclcpp geometry_msgs std_msgs)

# Install targets
install(TARGETS arm_controller assembly_planner
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch worlds urdf meshes config
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS scripts/arm_control_node.py
  DESTINATION lib/${PROJECT_NAME}
)

# Testing
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()