cmake_minimum_required(VERSION 3.8)
project(lab_config)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(std_msgs REQUIRED)

# Generate services
rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/ChangeRange.srv"
  "srv/StashRange.srv"
  "srv/GetRange.srv"
  "srv/GetAllColorName.srv"
  DEPENDENCIES
  std_msgs
)

# Install Python scripts
install(PROGRAMS
  scripts/add_color_dialog.py
  scripts/lab_config_client_proxy_local.py
  scripts/lab_config_client.py
  scripts/lab_config_manager.py
  scripts/ui.py
  scripts/vid.py
  DESTINATION lib/${PROJECT_NAME}
)

# Install config files
install(DIRECTORY config
  DESTINATION share/${PROJECT_NAME}
)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install UI files
install(FILES
  scripts/add_color_dialog.ui
  scripts/ui.ui
  lab.ico
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
