cmake_minimum_required(VERSION 3.8)
project(xf_mic_asr_offline)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic -std=c++17)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)

# Generate messages and services
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/BuzzerState.msg"
  "srv/GetOfflineResult.srv"
  "srv/SetString.srv"
  DEPENDENCIES
  std_msgs
)

# Include directories
include_directories(
  include
)

# Link directories (adjust paths as needed)
link_directories(
  ${CMAKE_CURRENT_SOURCE_DIR}/lib/arm64
  ${CMAKE_CURRENT_SOURCE_DIR}/lib/x64
)

# C++ executable - commented out as it requires ROS1->ROS2 code migration
# The source code needs to be updated from ros/ros.h to rclcpp/rclcpp.hpp
# add_executable(voice_control src/voice_control.cpp)
# ament_target_dependencies(voice_control
#   rclcpp
#   std_msgs
# )
# rosidl_target_interfaces(voice_control
#   ${PROJECT_NAME} "rosidl_typesupport_cpp")
# target_link_libraries(voice_control
#   offline_record_lib
#   rt
#   dl
#   pthread
#   stdc++
# )
# install(TARGETS voice_control
#   DESTINATION lib/${PROJECT_NAME}
# )

# Install Python scripts
install(PROGRAMS
  scripts/asr_node.py
  scripts/awake_node.py
  scripts/get_result.py
  scripts/voice_control_color_sortting.py
  scripts/voice_control_color_track.py
  scripts/voice_control_remove_too_high.py
  scripts/voice_control_shape_recognition.py
  scripts/voice_control_track_and_grab.py
  scripts/voice_control_waste_classification.py
  DESTINATION lib/${PROJECT_NAME}
)

# Install Python modules
if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/src/xf_mic_asr_offline")
  install(DIRECTORY src/xf_mic_asr_offline
    DESTINATION lib/${PROJECT_NAME}
    FILES_MATCHING PATTERN "*.py"
  )
endif()

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install config files
install(DIRECTORY config
  DESTINATION share/${PROJECT_NAME}
)

# Install audio directory
if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/audio")
  install(DIRECTORY audio
    DESTINATION share/${PROJECT_NAME}
  )
endif()

# Install voice directory
if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/voice")
  install(DIRECTORY voice
    DESTINATION share/${PROJECT_NAME}
  )
endif()

# Install library files
install(DIRECTORY lib
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
