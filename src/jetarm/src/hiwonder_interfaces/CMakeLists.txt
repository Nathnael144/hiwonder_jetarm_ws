cmake_minimum_required(VERSION 3.8)
project(hiwonder_interfaces)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(diagnostic_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(action_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)

# Generate messages
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/Buzzer.msg"
  "msg/Led.msg"
  "msg/SerialServoBool.msg"
  "msg/SerialServoMove.msg"
  "msg/SerialServoSelect.msg"
  "msg/Euler.msg"
  "msg/SetPose.msg"
  "msg/SetPoseEuler.msg"
  "msg/ServoState.msg"
  "msg/ServoStateList.msg"
  "msg/ServoMove.msg"
  "msg/JointMove.msg"
  "msg/JointRange.msg"
  "msg/JointsRange.msg"
  "msg/Link.msg"
  "msg/ObjectInfo.msg"
  "msg/ObjectPose.msg"
  "msg/ObjectsInfo.msg"
  "msg/ImageSize.msg"
  "msg/PixelPosition.msg"
  "msg/RawIdPosDur.msg"
  "msg/MultiRawIdPosDur.msg"
  "msg/EulerAngles.msg"
  "msg/Grasp.msg"
  "msg/GraspState.msg"
  "srv/SerialServoTrigger.srv"
  "srv/SetInt8.srv"
  "srv/SetUint8.srv"
  "srv/SetStringBool.srv"
  "srv/SetRobotPose.srv"
  "srv/GetRobotPose.srv"
  "srv/SetJointsValue.srv"
  "srv/SetLink.srv"
  "srv/GetLink.srv"
  "srv/SetJointRange.srv"
  "srv/GetJointRange.srv"
  "srv/SetJointValue.srv"
  "srv/SetTarget.srv"
  "srv/GetTarget.srv"
  "srv/GetServoState.srv"
  "srv/SetRoi.srv"
  "action/Move.action"
  DEPENDENCIES
  std_msgs
  geometry_msgs
  action_msgs
  diagnostic_msgs
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
