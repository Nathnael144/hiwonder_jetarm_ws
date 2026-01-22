cmake_minimum_required(VERSION 3.8)
project(jetarm_6dof_functions)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)

# Install Python scripts
install(PROGRAMS
  finger_trace.py
  scripts/actions.py
  scripts/calibration.py
  scripts/color_sorting.py
  scripts/color_tracking.py
  scripts/face_mask.py
  scripts/face_mesh.py
  scripts/face_tracking.py
  scripts/finger_track.py
  scripts/hand_gesture.py
  scripts/kcf_tracking.py
  scripts/mankind_pose.py
  scripts/tag_stackup.py
  scripts/tag_test.py
  scripts/tag_tracking.py
  scripts/transform.py
  scripts/utils.py
  scripts/waste_classification.py
  scripts/yolov5_onnx.py
  DESTINATION lib/${PROJECT_NAME}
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
