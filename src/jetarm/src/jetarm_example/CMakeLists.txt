cmake_minimum_required(VERSION 3.8)
project(jetarm_example)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)

# Install all Python scripts from src subdirectories
file(GLOB_RECURSE python_scripts "src/*/*.py")
foreach(script ${python_scripts})
  get_filename_component(script_name ${script} NAME)
  install(PROGRAMS ${script}
    DESTINATION lib/${PROJECT_NAME}
    RENAME ${script_name}
  )
endforeach()

# Install all launch files from src subdirectories
file(GLOB_RECURSE launch_files "src/*/*.launch")
foreach(launch ${launch_files})
  get_filename_component(launch_dir ${launch} DIRECTORY)
  get_filename_component(launch_subdir ${launch_dir} NAME)
  install(FILES ${launch}
    DESTINATION share/${PROJECT_NAME}/launch/${launch_subdir}
  )
endforeach()

# Install Simple_library Python modules
install(DIRECTORY src/Simple_library
  DESTINATION lib/${PROJECT_NAME}
  FILES_MATCHING PATTERN "*.py"
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
