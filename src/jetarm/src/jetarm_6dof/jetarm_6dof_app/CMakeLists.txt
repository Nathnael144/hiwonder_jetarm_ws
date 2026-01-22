cmake_minimum_required(VERSION 3.8)
project(jetarm_6dof_app)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)

# Install Python scripts (skip broken symlinks and non-Python files)
install(PROGRAMS
  scripts/actions.py
  scripts/calibration.py
  scripts/color_tracker.py
  scripts/face_tracker.py
  scripts/finger_trace.py
  scripts/hand_gesture.py
  scripts/handeye_calibration.py
  scripts/heart.py
  scripts/node.py
  scripts/object_sortting.py
  scripts/object_tracking.py
  scripts/shape_recognition.py
  scripts/tag_stackup.py
  scripts/utils.py
  scripts/waste_classification.py
  scripts/yolov5_onnx.py
  DESTINATION lib/${PROJECT_NAME}
)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install waste_pcm directory
install(DIRECTORY waste_pcm
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
