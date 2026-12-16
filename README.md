# Dry-land irrigation robot simulation

A ROS 2 simulation of a four-wheeled robot in a farm environment. The controller uses camera images to identify grey patches representing dry soil and laser scans to respond to obstacles.

![ROS 2](https://img.shields.io/badge/ROS%202-125e60?style=flat-square) ![Gazebo](https://img.shields.io/badge/Gazebo-264663?style=flat-square) ![Python](https://img.shields.io/badge/Python-435778?style=flat-square) ![OpenCV](https://img.shields.io/badge/OpenCV-126557?style=flat-square)

## What the controller sees

```mermaid
flowchart TD
    I["Camera image"] --> M["Greyscale mask"]
    M --> D["Detect simulated dry area"]
    L["Laser scan"] --> O["Check for obstacles"]
    D --> C["Controller"]
    O --> C
    C --> V["Velocity commands"]
    C --> S["Timed irrigation simulation"]
```

The [controller](src/irrigation_bot/irrigation_bot/irrigation_bot.py) thresholds grey values from 100 to 180. A detected patch can trigger a five-second simulated spray cycle. The colour convention belongs to the simulated world. It does not measure soil moisture.

## Explore the source

| Component | Entry point |
| --- | --- |
| Robot geometry and joints | [Robot description](src/irrigation_bot/urdf/irrigation_bot.urdf) |
| Simulation environment | [Farm world](src/irrigation_bot/worlds/irrigation_world.sdf) |
| Gazebo, RViz and robot startup | [Simulation launch file](src/irrigation_bot/launch/sim_launch.py) |
| Separate forward-motion example | [Simple mover](src/irrigation_bot_controller/irrigation_bot_controller/simple_mover.py) |

## Build in a clean ROS 2 workspace

Use a Linux ROS 2 environment with `colcon`, Gazebo Classic integration (`gazebo_ros`), RViz2, `xacro`, `robot_state_publisher`, `cv_bridge`, OpenCV and NumPy. Source your installed ROS 2 distribution first. Use a fresh directory and copy only the source packages, since the repository also contains generated build data.

```bash
git clone https://github.com/VedhasMore/Autonomous-Dry-Land-Irrigation-Bot.git
mkdir -p irrigation_ws/src
cp -R Autonomous-Dry-Land-Irrigation-Bot/src/irrigation_bot irrigation_ws/src/
cd irrigation_ws
colcon build --packages-select irrigation_bot
source install/setup.bash
ros2 launch irrigation_bot sim_launch.py
```

In another sourced terminal, use `ros2 topic list` to check for the image, scan and velocity topics. If the model loads but the controller stays idle, compare the simulation topic names with the subscriptions in the controller. The separate simple mover publishes forward commands and is unnecessary for the main launch.
