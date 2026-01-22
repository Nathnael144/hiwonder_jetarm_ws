cmake_minimum_required(VERSION 3.8)
project(jetarm_6dof_rgbd_cam)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)

# Install Python scripts
install(PROGRAMS
  scripts/1_get_depth_rgb_img.py
  scripts/2_distance_measure.py
  scripts/3_rgb_depth_image_to_point_cloud.py
  scripts/4_remove_edges.py
  scripts/5_pointcloud_cluster.py
  scripts/6_get_one_stable_object.py
  scripts/point_cloud_process_and_publish.py
  scripts/remove_too_high.py
  scripts/shape_recognition_down.py
  scripts/shape_recognition.py
  scripts/track_and_grab.py
  scripts/track_by_depth.py
  scripts/vc_remove_too_high.py
  scripts/vc_shape_recognition_down.py
  scripts/vc_track_and_grab.py
  DESTINATION lib/${PROJECT_NAME}
)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install voice directory
install(DIRECTORY voice
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
