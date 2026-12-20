# 6-DOF Hiwonder JetArm — Real-Time ROS 2 Perception, MoveIt 2 & Safe Gesture HRI

**Author:** Nathnael Biresaw Mengist (MSc Researcher, Electronics & Control Systems, KBTU)  
**Hardware Stack:** 6-DOF Hiwonder JetArm · NVIDIA Jetson Orin · STM32F407 · RGB-D Camera · ROS 2 (DDS) · OpenCV · MoveIt 2

---

## Overview

This repository contains the **ROS 2 workspace (`hiwonder_jetarm_ws`)** for real-time vision-guided robotic manipulation, MoveIt 2 motion planning, and touchless gesture-confirmed Human–Robot Interaction (HRI) deployed on a physical **6-DOF Hiwonder JetArm** powered by an **NVIDIA Jetson Orin** edge computer and **STM32F407** low-level servo controller.

*(For the companion **DeepSeek-7B + Moondream VLM + Fine-Tuned OpenVLA** language-conditioned manipulation stack built on this robot, see **[`OpenVLA-ROS2-JetArm-Manipulation`](https://github.com/Nathnael144/OpenVLA-ROS2-JetArm-Manipulation)**.)*

---

## Key Experimental Results

* **Object Detection & Spatial Localization:** **96.5% detection accuracy** with **2.1 px mean centroid error** and **3.4° orientation error** via calibrated OpenCV & RGB-D spatial transforms.
* **Touchless HRI Safety Protocol:** Multi-frame two-step temporal gesture confirmation (`>20` frames request, `>15` frames confirm, `>7` frames fist-cancel) with proximity joint-velocity limiting, achieving **94.2% gesture recognition accuracy** across 10 users with zero false triggers.
* **Closed-Loop Manipulation & Latency:** **92.8% static pick-and-place success** (**89.7% in dynamic scenes**) at **`73 ± 9 ms` end-to-end perception-to-actuation latency** over ROS 2 DDS.

---

## Workspace Packages (`src/jetarm/src/`)

| Package | Role |
|---|---|
| `jetarm_bringup` & `jetarm_driver` | Hardware bringup, ROS 2 DDS node orchestration, and STM32F407 serial/bus servo interfaces |
| `jetarm_6dof` & `jetarm_6dof_simulate` | URDF/Xacro robot description, ROS 2 MoveIt 2 kinematics/RViz2 launch configs (`demo.launch.py`, `moveit_rviz.launch.py`) |
| `hiwonder_imgproc` & `vision_utils` | Low-latency OpenCV color/shape segmentation, AprilTag pose estimation, and camera-to-base calibration |
| `hiwonder_grasp` & `hiwonder_transform` | 6-DOF inverse kinematics pick-and-place execution and TF2 coordinate transformations |
| `dataset_capture` | Synchronized RGB-D frame and joint/Cartesian action logging for imitation & VLA dataset collection |
| `jetarm_peripherals` | Depth camera, IMU, and peripheral sensor drivers |

---

## Build & Launch (ROS 2 Humble / Jazzy)

```bash
# Build workspace
colcon build --symlink-install
source install/setup.bash

# Launch 6-DOF MoveIt 2 & RViz2 planning environment
ros2 launch jetarm_6dof_moveit_config demo.launch.py

# Launch physical JetArm hardware bringup on NVIDIA Jetson Orin
ros2 launch jetarm_bringup bringup.launch.py
```
