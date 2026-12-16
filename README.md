# Irrigation robot simulation

A ROS 2 controller uses camera frames and laser scans to explore a simulated farm. Grey patches stand in for dry ground. When a patch fills enough of the frame, the controller starts a five-second watering timer.

![ROS 2](https://img.shields.io/badge/ROS%202-1B405A?style=flat-square) ![Gazebo](https://img.shields.io/badge/Gazebo-116B62?style=flat-square) ![OpenCV](https://img.shields.io/badge/OpenCV-385476?style=flat-square)

[Controller](src/irrigation_bot/irrigation_bot/irrigation_bot.py) · [Robot model](src/irrigation_bot/urdf/irrigation_bot_clean.urdf) · [Farm world](src/irrigation_bot/worlds/irrigation_world.sdf) · [Launch file](src/irrigation_bot/launch/sim_launch.py)

## From sensors to motion

```mermaid
flowchart LR
    I["Camera"]:::source --> G["Grey pixel mask"]
    G --> T["Watering timer"]
    L["Laser scan"]:::source --> O["Obstacle check"]
    T --> C["Motion control"]
    O --> C
    C --> V["Velocity command"]:::result
    classDef result fill:#0F6260,stroke:#4CB7AD,color:#FFFFFF,stroke-width:1.5px
    classDef source fill:#193A56,stroke:#649DCA,color:#FFFFFF
```

| Input | Response |
| --- | --- |
| A forward scan returns a distance below 0.5 m | Stop forward motion and turn left. |
| More than 20% of pixels have grey values between 100 and 180 | Start the timer if idle. Hold position while watering unless an obstacle takes priority. |
| Neither condition applies | Explore along a gentle curve. |

A 100 × 100 frame with exactly 2,000 matching pixels falls short. At 2,001, the timer starts. The mask responds to brightness, so shadows and other grey surfaces can trigger it too.

## Check the model without ROS

```bash
git clone https://github.com/VedhasMore/ros2-irrigation-sim.git
cd ros2-irrigation-sim
python -m unittest discover -s tests -v
```

The [tests](tests/test_description.py) check the launch assets, wheel joint names and sensor topic mappings. They do not run the physics simulator.

## Launch with Gazebo Classic

Use a Linux ROS 2 installation with `colcon`, `gazebo_ros`, Gazebo ROS plugins, RViz2, xacro, robot_state_publisher, cv_bridge, NumPy and OpenCV. Source ROS 2 first. From the repository root, copy only the source package into a fresh workspace to avoid old build outputs.

```bash
mkdir -p ../irrigation_ws/src
cp -R src/irrigation_bot ../irrigation_ws/src/
cd ../irrigation_ws
colcon build --packages-select irrigation_bot
source install/setup.bash
ros2 launch irrigation_bot sim_launch.py
```

In another sourced terminal, use `ros2 topic list` to find `/irrigation_bot/image`, `/irrigation_bot/scan` and `/cmd_vel`. Check that the sensor topics are publishing before inspecting the motion commands. The [simple mover](src/irrigation_bot_controller/irrigation_bot_controller/simple_mover.py) is a separate example and should stay off during this run.
