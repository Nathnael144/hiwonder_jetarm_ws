cmake_minimum_required(VERSION 3.8)
project(ros_robot_controller)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)

# Generate messages and services
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/Sbus.msg"
  "msg/ButtonState.msg"
  "msg/LedState.msg"
  "msg/BuzzerState.msg"
  "msg/MotorState.msg"
  "msg/MotorsState.msg"
  "msg/BusServoState.msg"
  "msg/GetBusServoCmd.msg"
  "msg/SetBusServoState.msg"
  "msg/PWMServoState.msg"
  "msg/GetPWMServoCmd.msg"
  "msg/SetPWMServoState.msg"
  "srv/GetBusServoState.srv"
  "srv/GetPWMServoState.srv"
  DEPENDENCIES
  std_msgs
  geometry_msgs
)

# Install Python scripts
install(PROGRAMS
  scripts/ros_robot_controller_node.py
  scripts/create_udev_rules.sh
  DESTINATION lib/${PROJECT_NAME}
)

# Install udev rules
install(FILES
  scripts/99-ttyACM0.rules
  DESTINATION share/${PROJECT_NAME}
)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
