# The physical robot as the experiment environment: Hiwonder ROSpider, MangDang Mini Pupper, and alternatives

Checked on 2026-12-15. Prices are US dollars from the vendor's own store on that date unless a line says otherwise.

## What the author should know from this angle

A small legged robot walking around an ordinary home is the most real environment on offer, but it cannot meet two of the experiment platform's requirements live: the same actions never give the same observations twice, and a home supplies no ground truth (object identities, object poses, the robot's own pose) to score against; both gaps close only by recording every run on the robot and feeding the learner the recording, which replays byte-identically, with approximate ground truth built from the lidar map or from printed marker tags.

Of the two robots under consideration, the Hiwonder ROSpider is the better-instrumented: a 360-degree lidar, a depth camera and an IMU in one kit for about 1,190 to 1,500 dollars with a computer, and a stock walking command that is already discrete ("take N steps of this gait in this direction"); but it has only been on sale since February 2026, has no independent reviews that I could find, and no simulator ships a model of it.

The MangDang Mini Pupper 2 is sold out at the vendor and is being superseded by the Mini Pupper 4, which went to Kickstarter on 2026-12-15 with vendor-published MuJoCo models, ROS 2 Jazzy and an optional lidar: a much better simulator story than either original candidate, on pre-release hardware.

The robots in this class that simulators already model well are the Unitree Go2 (only the roughly 14,000 dollar EDU variant is officially programmable, and its stock walking controller exists in no simulator) and the wheeled TurtleBot3 and TurtleBot 4 (maintained Gazebo simulators with matching sensors; the TurtleBot 4 is being sold until stock runs out).

On real hardware a tick is slow: about one second per gait step on the ROSpider, so one battery charge is about 3,600 ticks and a 30,000-tick run is more than eight charges.

## How to read the confidence marks

- "read directly" means I opened the page named and the fact is on it.
- "search summary" means a web search returned the fact with that URL, but I did not open the page myself.
- "inference" means I derived it from facts above it; the derivation is stated.
- "from memory" means I did not check it today.

## What the experiment platform needs, judged for any physical robot

These nine needs come from the experiment platform that currently runs the learner in grid worlds. The answers below apply to every robot in this file; the per-robot sections only add what differs.

1. An egocentric sensor stream (colour, depth, 2-D lidar, self-motion signals). Met by the ROSpider and by a lidar-equipped Mini Pupper; see each section for exact sensors.

2. A small discrete action alphabet (forward, back, turn left, turn right, strafe, stand), with a stock gait controller doing the leg work. Met. The ROSpider's own command is step-counted. The Mini Pupper takes a velocity command, which becomes discrete by holding a fixed velocity for a fixed time.

3. Stepped synchronously from Python, one tick at a time, headless. Not met in the simulator sense. A real robot runs on wall-clock time and cannot be paused. A tick has to be defined as "send one discrete command, wait for the motion to finish, then take the newest sensor readings". Sensor readings arrive on their own clocks and must be paired by timestamp.

4. Reproducible, ideally byte-identical. Not met live, and cannot be: floor friction, battery voltage, servo temperature, lighting and people all vary. It is met for a RECORDING: a recorded sensor and command log replays byte-identically. The platform's byte-identical acceptance gate can therefore only be run on recordings, never on the live robot. (inference)

5. Things that move on their own, and things that respond to the agent. Met, and richly: people, pets, doors, curtains, light changes; the robot can push light objects, and the ROSpider's arm can pick things up. None of it is controllable or repeatable.

6. Ground truth for the scoring side only. Not met. A home has no object labels and no pose oracle. Substitutes: the robot's own lidar mapping pose (the ROSpider ships slam_toolbox, RTAB-Map and Nav2 with AMCL localisation) as an approximate robot pose; printed AprilTag markers on objects (the ROSpider ships AprilTag recognition lessons) as approximate object identity and pose. Both are estimates with error, and both come from the same sensors the learner sees. (https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/5_Mapping_and_Navigation_Course.html ; https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html) Keeping them away from the learner is easy: they are separate recorded topics.

7. Long runs of tens of thousands of ticks. Possible but slow and battery-bound; see "What a tick is on real hardware" below.

8. A path to the physical robot. Trivially met: this is the robot. The reverse question matters instead: can a simulator be made to look like this robot? That needs a robot description file (URDF) and sensor numbers, which each section lists.

9. Licence and access. A purchase; no gated dataset.

## Recording, and running the learner off the robot

- Both candidate robots run ROS 2 (the Robot Operating System), whose recorder is the "ros2 bag" command. With the MCAP storage plugin the recording is a single MCAP file: install the package named ros-DISTRO-rosbag2-storage-mcap on the robot and record with `ros2 bag record -s mcap --all`. (read directly: https://mcap.dev/guides/getting-started/ros-2)
- MCAP became the default recording format in ROS 2 Iron; the change was merged in December 2022. ROS 2 Humble, which both candidate robots ship with, still defaults to SQLite files, so MCAP has to be asked for explicitly. (search summary: https://foxglove.dev/blog/mcap-as-the-ros2-default-bag-format ; https://github.com/ros2/rosbag2/issues/1160)
- A workstation can read those MCAP files with no ROS installed. The Python package mcap-ros2-support "has no dependencies on ROS2 itself or a ROS2 environment"; latest version 0.7.0, released 2026-12-02; installed with pip. (read directly: https://pypi.org/project/mcap-ros2-support/) This matters because the project's workstation has no ROS and no root access, and it fits the platform's existing open-loop replay of recorded streams.
- Live off-board control is documented by both vendors. Hiwonder: put the robot on the home router ("STA LAN mode") and keep the robot and the PC on the same subnet; it advises against the robot's own hotspot for this. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/5_Mapping_and_Navigation_Course.html) MangDang: same Wi-Fi network and the same ROS_DOMAIN_ID value on robot and PC. (read directly: https://minipupperdocs.readthedocs.io/en/latest/guide/ROS2Guide.html)
- The obstacle for the project's workstation: both vendors assume the PC also runs ROS 2 Humble, installed with the system package manager on Ubuntu 22.04. The workstation is Ubuntu 24.04 with no root. Ways around it that need no root: (a) do not talk ROS from the workstation at all: record on the robot, copy the MCAP file, replay it into the learner; (b) for closed-loop runs, run a small bridge on the robot that speaks a plain socket or websocket protocol, and connect to it from ordinary Python on the workstation; (c) install ROS 2 in user space through RoboStack, which now recommends the pixi package manager and has channels for Humble and Jazzy. (search summary for c: https://robostack.github.io/GettingStarted.html ; options a and b are inference)
- A closed-loop learner over Wi-Fi adds network delay and occasional dropped messages to every tick. With one-second ticks this is tolerable. (inference)

## What a tick is on real hardware

ROSpider (figures sourced in its section):
- A fresh lidar scan every 0.1 s (10 rotations per second).
- A fresh depth and colour frame every 0.07 to 0.2 s (5 to 15 frames per second).
- One gait step takes 1 second by default (the "time" parameter, "single step duration"), and the step command takes a step count. The natural tick is therefore one gait step: 1 second, during which about 10 scans and 5 to 15 camera frames arrive. The learner would see either the last reading of the tick or all of them.
- Default stride is 40 mm (range 0 to 65 mm), and the vendor's lidar demo mode quotes 0.02 to 0.1 m/s, so one tick moves the body a few centimetres. (inference from the two vendor figures)
- Battery life is stated as 60 minutes, so about 3,600 one-second ticks per charge. A run of 30,000 ticks is about 8.3 hours of walking, which is more than 8 full charges at 2 to 3 hours each with a single battery. (inference; arithmetic on vendor figures)

Mini Pupper 2 (figures sourced in its section):
- Lidar (the optional STL-06P) at 10 rotations per second.
- The stock trot controller runs at 0.015 s per control step, with a full gait cycle of 24 control steps, which is 0.36 s. Maximum commanded speed is 0.20 m/s forward and sideways, and 2 rad/s turning, so one gait cycle moves the robot at most about 7 cm. (inference from the controller's configuration file)
- Battery life is not stated by the vendor. One third-party listing says 0.75 hours.

Unitree Go2, through the unofficial Wi-Fi interface (figures sourced in its section): lidar point cloud about 7 times a second, joint angles once a second.

## Candidate 1: Hiwonder ROSpider (18-servo hexapod)

What it is. A six-legged walking robot kit with an arm, a lidar, a camera and an on-board computer, sold for robotics teaching. It runs Ubuntu 22.04.5 with ROS 2 Humble. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html)

Age. The store listing was created 2026-01-29 and published 2026-02-06. (read directly: https://www.hiwonder.com/products/rospider.json)

Sensors.
- 2-D lidar, 360 degrees. The manual says "The robot is equipped with the LD19 LiDAR" and that it settles at 10 rotations per second. The store listing instead names the "STL-19P D500 LiDAR". These are two related LDROBOT models; which one ships is not settled. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html ; https://www.hiwonder.com/products/rospider.json)
  - LD19: range 0.02 to 12 m, 10 rotations per second, 4,500 distance samples per second, angular resolution 1 degree or better, accuracy 10 mm between 0.3 and 12 m, serial link at 230400 baud. (read directly: https://www.waveshare.com/wiki/DTOF_LIDAR_LD19)
  - STL-19P: range 0.03 to 12 m, 10 rotations per second, 5,000 samples per second, angular resolution 0.72 degrees or better, accuracy 10 mm up to 0.5 m, 20 mm up to 2 m, 30 mm up to 12 m. (read directly: https://www.waveshare.com/wiki/D500_LiDAR_Kit)
  - Either way a scan is about 450 to 500 range readings in one horizontal plane. (inference: samples per second divided by rotations per second)
- Depth camera: "Aurora930 Pro", a structured-light camera. Working distance 0.30 to 3.00 m. Depth, colour and infrared images at 640x400 or 320x240. 5 to 15 frames per second. Field of view 71 degrees horizontal by 46 degrees vertical. Depth accuracy 8 mm at 1 m. USB 2.0. (read directly: https://wiki.hiwonder.com/projects/Aurora930-Pro/en/latest/docs/1.Introduction_to_Depth_Camera.html)
  - The minimum range of 0.30 m means anything closer than 30 cm to the camera has no depth reading; near the robot only the lidar's single plane sees obstacles. (inference)
  - Maker conflict: the ROSpider manual calls it an Orbbec camera; Hiwonder's own camera page calls it "Deptrum Aurora 930 Series" and does not mention Orbbec. This decides which driver software applies. (read directly: both URLs above)
  - The Starter kit has a plain colour camera instead of the depth camera; the depth camera is in the Standard, Advanced and Ultimate kits. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html)
- IMU (motion sensor): a QMI8658 on the motor control board. Raw readings are published on the ROS topic /ros_robot_controller/imu_raw. A six-direction calibration procedure is provided, with the caveat "Calibration is only to reduce deviation." (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html ; https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/2_Motion_Control_Course.html)
- Servo feedback: 24 "smart high-voltage bus servos" of types HX-12H, HTS-20H and HX-35H (18 in the legs, 6 in the arm). Positions are numbers from 0 to 1000 and the vendor's PC tool reads them back. (read directly: both manual URLs above) The HX-35H type is described on a sibling product's page as having temperature and voltage feedback and a position potentiometer. (read directly: https://www.hiwonder.com/products/jethexa.json) Whether joint angles are published as a ROS topic is not stated in the pages I read.
- Foot contact sensors: none listed anywhere in the manual or store page.
- Microphones: a 6-microphone array (Ultimate kit) or a voice box (Advanced kit). (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html)

Compute. A Raspberry Pi 5, Jetson Nano, Jetson Orin Nano or Jetson Orin NX runs ROS; an STM32F407VET6 board drives the servos and reads the IMU. Storage is a 64 GB card (Pi 5, Nano) or a 128 GB solid-state drive (Orin). (read directly: https://www.hiwonder.com/products/rospider.json)

How motion is commanded. The vendor's Python call is
`move(gait=1, stride=40.0, height=15.0, direction=0, rotation=0.0, time=1, steps=0, interrupt=True, relative_height=False)`.
- gait: 0 stop, 1 ripple gait, 2 tripod gait (the page's text and its code comment disagree on which number is which).
- stride: 0 to 65 mm. height (foot lift): 0 to 50 mm.
- direction: 0 to 360 degrees, 0 is forward, increasing counter-clockwise. So strafing and diagonal walking are the same command with a different angle.
- rotation: turning; described in one place as an angle and in another as radians per second.
- time: seconds per step, default 1. steps: number of steps, 0 means walk until told otherwise.
(read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/2_Motion_Control_Course.html)
- A discrete action alphabet is therefore practical with no extra controller: forward is direction 0 with steps 1; back is direction 180; strafe is 90 or 270; turns use rotation; stand is gait 0. (inference)
- Body height can also be commanded, from 30 mm below to 90 mm above the starting posture, and body tilt through a pose call. (read directly: same URL)
- A keyboard driving node (`ros2 launch peripherals teleop_key_control.launch.py`), a wireless gamepad and a phone app are included. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/5_Mapping_and_Navigation_Course.html)
- The pages I read never name a standard velocity command topic (cmd_vel). Not confirmed either way.

Odometry (the robot's own estimate of how far it moved). The manual only says mapping needs odometry and that "odometry relies on the IMU", and advises walking slowly because "the lower the robot's running speed, the smaller the relative error of the odometry." How step-based distance is estimated is not explained. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/5_Mapping_and_Navigation_Course.html) Expect a poor self-motion signal. (inference)

Battery. 11.1 V 6000 mAh lithium pack, "60 min" stated life; charging takes about 2 to 3 hours. (read directly: https://www.hiwonder.com/products/rospider.json ; https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html)

Weight. 3.2 kg for the Ultimate kit. (read directly: https://www.hiwonder.com/products/rospider.json)

Prices on 2026-12-15 (read directly: https://www.hiwonder.com/products/rospider.json):

| Kit | No computer | Raspberry Pi 5 8GB | Jetson Nano 4GB | Orin Nano Super 8GB | Orin NX Super 8GB | Orin NX Super 16GB |
|---|---|---|---|---|---|---|
| Starter (colour camera, no depth) | 799.99 | 1089.99 | 1159.99 | 1399.99 | 1699.99 | 2249.99 |
| Standard (depth camera) | 899.99 | 1189.99 | 1259.99 | 1499.99 | 1799.99 | 2349.99 |
| Advanced (adds voice box) | 959.99 | 1249.99 | 1319.99 | 1559.99 | 1859.99 | 2409.99 |
| Ultimate (adds microphone array) | 999.99 | 1289.99 | 1359.99 | 1599.99 | 1899.99 | 2449.99 |

A US reseller listed the Starter kit without computer at 919.99 on 2026-10-14. (read directly: https://www.robotshop.com/products/hiwonder-rospider-ros2-hexapod-robot-with-jetson-raspberry-pi-multimodal-large-ai-models-chatgpt-3d-vision-slam-mapping-navigation-starter-kit-without-controller)

The manual's packing lists show the arm in all four kits. (read directly, but taken from a long page through an automated summary; verify before ordering: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html)

Robot description file and simulators.
- A URDF model exists: package rospider_description, file rospider.xacro, with parts for the base, lidar, IMU, depth camera, arm and gripper. It is distributed as a "simulations" zip, a VMware virtual machine image and installer, all on Google Drive, not in a public code repository. (read directly: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/10_Movelt_&_Gazebo_Simulation.html)
- The Gazebo section only shows how to open the model (`ros2 launch robot_gazebo worlds.launch.py`) and move it with the mouse. It does not state the Gazebo version, does not describe the simulated robot walking, and does not name simulated lidar or camera plugins. (read directly: same URL)
- No simulator's model library includes the ROSpider: it is absent from MuJoCo Menagerie's list (read directly: https://github.com/google-deepmind/mujoco_menagerie), and I found no model of it in any other library.
- A vendor article claims "a fully open-source GitHub repository"; I could not find its address. (search summary: https://www.hackster.io/HiwonderRobot/bio-mimetic-hexapod-navigation-fusing-tof-lidar-with-18-dof-7dc5cd)

Weaknesses reported by owners. I found no independent review or owner report of the ROSpider itself; it has been on sale for ten months. What exists:
- The vendor documentation contradicts itself on the lidar model, the depth camera maker, the gait numbering, the default stride (15 or 40) and the units of the rotation parameter (all noted above).
- An owner of a sibling Hiwonder robot (JetAuto) reported on 2026-04-21 that the vendor's system image "does not boot on Jetpack 6.2" and that it took "a few weeks of working at it" to find an undocumented fix. (read directly: https://forums.developer.nvidia.com/t/my-super-wonderful-experience-with-jetson-orin-nano-and-the-hiwonder-jet-auto/367248)
- The software arrives as a prebuilt system image and Google Drive archives, so reproducing the robot's software stack elsewhere depends on those downloads staying available. (inference)

Confidence: high on sensors, prices and the motion command; medium on battery life (vendor claim only); low on anything about real-world reliability, odometry quality and simulated walking, because no independent source exists.

## Candidate 2: MangDang Mini Pupper 2 and Mini Pupper 2 Pro (12-servo quadruped)

What it is. A palm-sized four-legged robot derived from the Stanford Pupper design, with a Raspberry Pi on board. The Mini Pupper 2 Pro did exist: it was the 2022 Kickstarter tier whose servos report position, velocity and torque, where the plain Mini Pupper 2 servos report position only. (read directly: https://www.cnx-software.com/2022/10/19/mini-pupper-2-raspberry-pi-4-cm4-robot-dog-esp32-ros2-servo-feedback/)

Availability today. The vendor store lists only "Mini Pupper 2" (no Pro). The Pre-assembled Kit is 649.00 and shows "Sold out"; the Legs Pre-assembled Kit is 604.00; an upgrade kit with a Raspberry Pi Compute Module 4 is 399.00. The store's product feed marks all three as unavailable. (read directly: https://mangdang.store/products/mp2 ; https://mangdang.store/products.json?limit=50) The 2022 Kickstarter prices were 429 for the Mini Pupper 2 basic kit and 529 for the Pro basic kit, without a Raspberry Pi. (read directly: the cnx-software URL above)

Sensors.
- Servo position feedback on all 12 joints (Pro: also velocity and torque). (read directly: cnx-software URL above)
- An IMU; the model is not named in any page I read. (read directly: cnx-software URL above)
- A touch sensor, a microphone and speaker, and a 320x240 face display. (read directly: cnx-software URL above)
- Lidar is an extra: the STL-06P module, 119.00 at the vendor store. The vendor says "We can ONLY guarantee that the STL-06P Lidar module works seamlessly with our official source code." (read directly: https://mangdang.store/products.json?limit=50 ; https://minipupperdocs.readthedocs.io/en/latest/guide/Features.html) STL-06P figures: 10 rotations per second, 5,000 samples per second, 0.02 to 12 m. (search summary: https://www.sensorlidar.com/products/ldrobot-stl-06p-lidar-outdoor-light-resistance-60klx-5000hz-12m-360-scanning-support-ros1-and-ros2-replaces-ld06-lidar)
- Camera is an extra: a single Raspberry Pi camera (version 1.3 or 2); the vendor sells an OV5647 5-megapixel module for 8.00. (read directly: https://minipupperdocs.readthedocs.io/en/latest/guide/Features.html ; https://mangdang.store/products.json?limit=50) The 2022 announcement also listed support for the OAK-D-Lite depth camera. (read directly: cnx-software URL above)
- No depth camera in any kit. No foot contact sensors listed.

Compute. A Raspberry Pi 4 or Compute Module 4, plus an ESP32 microcontroller. (read directly: cnx-software URL above)

Size and battery. 450 g, about 210 x 110 x 140 mm, payload up to 200 g, 1,000 mAh battery. (read directly: cnx-software URL above) The vendor's spare battery is 7.4 V 1000 mAh. (read directly: https://mangdang.store/products.json?limit=50) Battery life: not stated by the vendor; one third-party listing says 0.75 hours. (search summary: https://robozaps.com/products/mini-pupper-2)

How motion is commanded. Through ROS 2 velocity messages: the documented way to drive it is `ros2 run teleop_twist_keyboard teleop_twist_keyboard`, from the robot or from a PC on the same network. (read directly: https://minipupperdocs.readthedocs.io/en/latest/guide/ROS2Guide.html) The stock walking controller's configuration: control step 0.015 s, 24 control steps per gait cycle, maximum 0.20 m/s forward and sideways, maximum turn rate 2 rad/s. (read directly: https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/stanford_controller/stanford_controller/Config.py) A discrete alphabet is practical as "hold one fixed velocity for one fixed time", but the distance covered per action will vary with the floor. (inference)

Software state.
- Repository mini_pupper_ros, Apache-2.0 licence, no tagged releases. The Humble branch (ros2-dev, Ubuntu 22.04) had its last commit on 2026-05-30; in May 2026 it replaced the CHAMP walking controller with ros2_control. A ros2-jazzy branch (Ubuntu 24.04) was last updated 2026-10-23. (read directly: https://github.com/mangdangroboticsclub/mini_pupper_ros ; https://github.com/mangdangroboticsclub/mini_pupper_ros/commits/ros2-dev ; https://github.com/mangdangroboticsclub/mini_pupper_ros/branches/all ; https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-jazzy/README.md)
- On 2026-06-08 the vendor announced ROS 2 Jazzy support on Ubuntu 24.04 working with Gazebo Harmonic, and said goodbye to Humble. (read directly: https://discourse.openrobotics.org/t/new-ros-2-features-for-mini-pupper-2/50806)
- Lidar mapping and navigation (SLAM Toolbox and Nav2) and camera-based person following exist; the vendor notes the navigation settings are "tuned for table-area environments". (read directly: same URL)

Robot description file and simulators. The repository contains a mini_pupper_description package (URDF) and a mini_pupper_simulation package launched with `ros2 launch mini_pupper_simulation bringup.launch.py`; a camera was added to the URDF for Gazebo in November 2025. (read directly: https://github.com/mangdangroboticsclub/mini_pupper_ros ; https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/docs/detailed-setup-guide.md ; https://github.com/mangdangroboticsclub/mini_pupper_ros/commits/ros2-dev) No general simulator library ships it: it is absent from MuJoCo Menagerie. (read directly: https://github.com/google-deepmind/mujoco_menagerie)

Weaknesses reported by owners.
- A magazine review of the Mini Pupper line (the page does not say which generation; around August 2022) scored it 8 out of 10 and reported "we had huge trouble on carpeted floor", "Movement of Mini Pupper looks fairly odd", and that it "Might stay on your desk though". (read directly: https://magazine.raspberrypi.com/articles/mini-pupper-robot-review)
- The vendor's own navigation is tuned for a table top. (above)
- It is tiny: a lidar a few centimetres above the floor in a home sees furniture legs and skirting boards, not rooms of objects. (inference)
- Sold out, and the vendor's attention has moved to the Mini Pupper 4. (above and below)

Confidence: high on software state and prices; medium on hardware figures (most come from a 2022 launch article); low on battery life and on real-home performance.

## Candidate 3 (found during this check): MangDang Mini Pupper 4 and 4+

What it is. The successor to the Mini Pupper 2. The vendor announced it on 2026-10-26, and a Kickstarter campaign was announced for 2026-12-15, the day of this check. (read directly: https://discourse.openrobotics.org/t/we-made-a-new-ros-robot-mini-pupper-4/59197 ; https://discourse.openrobotics.org/t/mang-dang-creators-of-the-mini-pupper-joins-the-osra-a-mini-pupper-4-giveaway/60843) The ROS community newsletter describes it as "a desktop quadruped robot that runs ROS 2 Jazzy out of the gate and supports a full RL training pipeline", able to carry various small computers and a lidar. (read directly: https://discourse.openrobotics.org/t/ros-news-for-the-week-of-december-7th-2026/60850)

Variants and hardware. Three models with weighed masses: Mini Pupper 4 (ESP32 only, 413.4 g), Mini Pupper 4+ (Raspberry Pi 5 plus ESP32, 630.5 g, shown with an optional lidar), Mini Pupper 4Q (Arduino UNO Q, 424 g, camera as an optional accessory). Actuators are the vendor's MD-300-150 modules. (read directly: https://github.com/mangdangroboticsclub/mini-pupper-4-sim) The vendor sells that actuator separately for 75.00 and says it reports position, velocity, current and temperature. (read directly: https://mangdang.store/products.json?limit=50)

Price. A limited "Pioneer Program" unit was 299 with an expected Kickstarter price of about 399; a "Secret Reward" tier of 339 is also mentioned. Which variant these prices buy is not stated. (read directly: https://mangdang.store/products/mini-pupper-4.json ; giveaway URL above)

Simulators and software. This is the important part.
- Vendor repository mini-pupper-4-sim, "Home of the Mini Pupper v4 digital twins", Apache-2.0: MuJoCo model files, a URDF export, an IMU in the model, measured sensor noise; environments for GPU simulation (mjlab on MuJoCo Warp) and a CPU mode on plain MuJoCo. It asks for Python 3.12, the uv package manager, and for GPU use an NVIDIA driver 580 or newer. (read directly: https://github.com/mangdangroboticsclub/mini-pupper-4-sim) Those are exactly what the project's workstation has. Lidar and camera are NOT in the simulated model: the camera is "not part of the model" and the text does not describe a modelled lidar. (read directly: same URL)
- Vendor repository mini-pupper-4-ros: ROS 2 Jazzy, in simulation (Gazebo and MuJoCo) and on hardware; lidar published on /scan; SLAM Toolbox and Nav2; in MuJoCo it offers both a learned walking policy and the classic Stanford gait. (read directly: https://github.com/mangdangroboticsclub/mini-pupper-4-ros)
- Seven vendor repositories for this robot were updated between 2026-12-09 and 2026-12-14, including a reinforcement learning library and a Python SDK. (read directly: https://github.com/orgs/mangdangroboticsclub/repositories?q=pupper_4)

Weaknesses. It is a crowdfunded product on its first day; delivery date, final sensors, lidar model, camera, battery life and real-world reliability are all unconfirmed. No depth camera is mentioned.

Confidence: medium on the software facts (read from the vendor's repositories); low on everything about the shipping product.

## Candidate 4: Unitree Go2 (12-motor quadruped, about 15 kg)

What it is. A knee-high robot dog with a 3-D lidar and a front camera, sold in four variants. It is in a different size and price class from the two candidates, and is listed here because it has the best simulator coverage of any small legged robot.

Variants, from the maker's own page (read directly: https://www.unitree.com/go2):

| | Air | Pro | X | EDU |
|---|---|---|---|---|
| Price | 1600 | 2800 | 4500 | contact sales |
| Programmable ("secondary development") | no | no | partial (symbol not defined on the page) | yes |
| Depth camera | no | no | no | yes |
| Foot force sensors | no | no | no | yes |
| Battery | 8000 mAh, about 1 to 2 h | same | same | 15000 mAh, about 2 to 4 h |
| Extra computer | none | none | none | optional Jetson Orin |

- Reseller prices for the EDU found by search: 13,900 and 15,637.50. (search summary: https://stemfinity.com/collections/robotics/products/unitree-go2-edu-ai-quadruped-robot-dog ; https://top3dshop.com/product/unitree-robotics-go2-edu)
- An independent integrator's table agrees: programming access is No for Air and Pro, Yes for EDU. (read directly: https://westonrobot.github.io/docs-legacy/robot_user_guide/unitree/go2.html)

Sensors. All variants: the maker's "4D LiDAR L2", field of view 360 by 96 degrees, minimum range 0.05 m, and a wide-angle colour camera. (read directly: https://www.unitree.com/go2) The L2's manual gives 5.55 rotations per second and 64,000 points per second. (search summary: https://oss-global-cdn.unitree.com/static/Unitree%204D%20LiDAR%20L2%20User%20Manual.pdf) This is a 3-D lidar, not the 2-D kind on the ROSpider.

How motion is commanded. The official Python SDK (unitree_sdk2_python, BSD-3-Clause, Python 3.8 or newer, installed from a clone, depends on cyclonedds 0.10.2) has a high-level "sport mode" example with velocity moves, stand up and down, and a camera example; the PC names the network interface the robot is plugged into. (read directly: https://github.com/unitreerobotics/unitree_sdk2_python) The C++ SDK is BSD-3-Clause and lists Ubuntu 20.04. (read directly: https://github.com/unitreerobotics/unitree_sdk2)

Unofficial route for the cheap variants. A community project gives ROS 2 access to Air, Pro and EDU over Wi-Fi: lidar point cloud and laser scan, front camera, IMU, joint states, odometry, velocity commands by joystick. Its limits: the lidar stream "now updates at 7 Hz", "joint states still arrive at 1 Hz", and robot firmware 1.1.15 and newer needs a per-device encryption key that must be fetched with a separate tool. BSD 2-clause licence; ROS 2 Humble, Iron and Rolling on Ubuntu 22.04. (read directly: https://github.com/abizovnuralem/go2_ros2_sdk) This depends on the maker not closing the door in a firmware update. (inference)

Robot description file and simulators.
- URDF: go2_description in the maker's unitree_ros repository, BSD-3-Clause. The same page warns "the Gazebo simulation cannot do high-level control, namely walking." (read directly: https://github.com/unitreerobotics/unitree_ros)
- MuJoCo Menagerie includes Unitree Go2 (12 joints, BSD-3-Clause). (read directly: https://github.com/google-deepmind/mujoco_menagerie)
- The maker's unitree_mujoco runs the same control programs in MuJoCo and on the robot, in C++ or Python, but "only supports low-level development"; lidar and camera simulation are not mentioned. (read directly: https://github.com/unitreerobotics/unitree_mujoco)
- NVIDIA Isaac Lab lists velocity-tracking training tasks for the Go2 (flat and rough terrain). (search summary: https://docs.nvidia.com/isaaclab/2.1/overview/available-environments)
- The catch: every simulator has the Go2's body, but none has its stock walking controller, which lives in closed firmware. In simulation a walking policy must be trained or borrowed, or the body moved kinematically. (inference from the three sources above)

Weaknesses. Only the EDU is officially programmable, at roughly nine times the Air's price. An owner reported the earlier L1 lidar "inconsistently publishing data" with heavy packet loss. (search summary: https://forum.mybotshop.de/t/unitree-go2-problem-with-the-lidar-4d-lidar-l1/998) A 15 kg robot that runs at 2.5 m/s or more is a different safety proposition in a home than a 3 kg hexapod. (inference)

Confidence: high on variants, prices and simulator presence; medium on data rates (third-party figures); low on EDU price (resellers only).

## Candidate 5: Petoi Bittle X V2 (9-servo palm-sized quadruped)

What it is. A 300-gram toy-grade robot dog driven by an ESP32 microcontroller, programmed in blocks, C++ or Python over a serial link. (read directly: https://guide.petoi.com/product/bittle-x-v2 ; https://petoi.com/pages/robot-dog-bittle-x-technical-specifications)

Facts. 9 servo joints; IMU is an MPU6050 or ICM42670 "depending on chip availability"; a back touch sensor; 7.4 V 1000 mAh battery, stated life 1 hour; 269 to 353 g; 190 x 153 x 107 mm standing; no lidar, no depth camera; a small AI camera module is a 28.99 add-on; servos with position feedback are a separately sold option. (read directly: https://petoi.com/pages/robot-dog-bittle-x-technical-specifications ; https://www.petoi.com/products.json?limit=30)

Prices on 2026-12-14: 238.99 to 298.99 without the arm, 335.99 to 350.99 with it. (read directly: https://www.petoi.com/products.json?limit=30)

Robot description file and simulators. No official URDF found. A community URDF (AIWintermuteAI/Bittle_URDF) was made for NVIDIA's simulators, and a community ROS 2 package builds on it. (search summary: https://www.hackster.io/shangxu/tutorial-for-simulating-bittle-in-isaac-sim-bb5b3c ; https://github.com/AIWintermuteAI/Bittle_URDF) Not in MuJoCo Menagerie. (read directly: https://github.com/google-deepmind/mujoco_menagerie)

Verdict. Unsuitable as the perception platform: it has no range sensor at all and no ROS on board. Useful only as a cheap gait toy.

Confidence: high.

## Candidate 6: Hiwonder JetHexa (18-servo hexapod, the ROSpider's predecessor)

Facts. Jetson Nano, Ubuntu 18.04, ROS 1 Melodic (not ROS 2). Lidar options EAI G4 or SLAMTEC C1; Astra Pro Plus depth camera; IMU on the expansion board; HX-35H bus servos with temperature and voltage feedback; 11.1 V 3500 mAh battery, 60 minutes; 2.5 kg. The vendor says it "integrates with Gazebo" and provides an accurate URDF. (read directly: https://www.hiwonder.com/products/jethexa.json)

Prices on 2026-12-15: 674.99 (Standard), 731.99 (Intermediate), 989.99 (Advanced), 1,087.99 (Ultimate). (read directly: same URL)

Verdict. Cheaper than the ROSpider with a similar body and a vendor Gazebo model, but frozen on a 2018 operating system and the retired ROS 1. Not recommended for new work; the ROSpider replaces it.

Confidence: high on facts; I did not check whether its Gazebo model walks.

## Candidate 7: Hiwonder PuppyPi (8-servo quadruped)

Facts. Raspberry Pi 4B or 5; ROS 2 Humble on Ubuntu 22.04 with the Pi 5 (ROS 1 with the Pi 4B); 8 joints (two per leg, so no sideways hip movement); a head camera with an 80-degree field of view at 480p; an IMU; a "TOF LiDAR" in the Pro kits (model not named); optional 3-joint arm; 7.4 V 2200 mAh battery; 720 g; 226 x 149 x 190 mm. (read directly: https://www.hiwonder.com/products/puppypi.json)

Prices on 2026-12-15: 589.99 to 979.99 (Standard, no lidar), 829.99 to 1,219.99 (Pro, with lidar), up to 1,279.99 (Pro Ultimate). (read directly: same URL)

Robot description file and simulators. A URDF exists: package puppypi_description, file puppy.xacro, with a lidar link. The ROS 2 simulation lesson only shows viewing it; a walking simulation is not described. (read directly: https://wiki.hiwonder.com/projects/PuppyPi/en/latest/docs/22.ROS2_Simulation_Course.html) Not in MuJoCo Menagerie. (read directly: https://github.com/google-deepmind/mujoco_menagerie)

Verdict. A cheaper lidar-carrying legged robot than the ROSpider, but no depth camera, and with two joints per leg it cannot strafe. Weaker than the ROSpider on every sensor.

Confidence: medium.

## Candidate 8: Hiwonder MechDog (8-servo quadruped)

Facts. ESP32 controller programmed in Python, Scratch or Arduino; built-in IMU; an ultrasonic distance sensor; an optional 320x240 camera module; 7.4 V 1500 mAh battery, "up to 60 minutes"; about 560 g. No ROS and no simulation are mentioned. (read directly: https://www.hiwonder.com/products/mechdog.json)

Prices on 2026-12-15: 299.99 to 569.99. (read directly: same URL)

Verdict. Unsuitable: no lidar, no depth, no ROS, no robot description file.

Confidence: high.

## Candidate 9: TurtleBot 4 and TurtleBot 4 Lite (wheeled baseline)

What it is. The reference ROS 2 teaching robot: an iRobot Create 3 wheeled base with a Raspberry Pi 4, a lidar and a depth camera.

Facts. RPLIDAR A1M8 lidar (360 degrees, 12 m range); OAK-D-Pro depth camera (Lite: OAK-D-Lite); top speed 0.31 m/s in safe mode, 0.46 m/s otherwise; 2.5 to 4 hours per charge; 3.9 kg (Lite 3.3 kg). (read directly: https://turtlebot.github.io/turtlebot4-user-manual/overview/features.html)

Simulator. An official one, installed as ROS packages: Gazebo Fortress with ROS 2 Humble on Ubuntu 22.04, Gazebo Harmonic with ROS 2 Jazzy on Ubuntu 24.04. (read directly: https://turtlebot.github.io/turtlebot4-user-manual/software/turtlebot4_simulator.html) The documented installation uses the system package manager, which needs root; the project's workstation has none.

Supply. The base's maker, iRobot, filed for bankruptcy protection in December 2025, and by January 2026 its manufacturer, Picea, was buying it; nobody in the thread could say whether the Create 3 base will keep being made. In January 2026 an Open Robotics representative relayed that the TurtleBot 4 is expected "to be available into late 2026", that a TurtleBot 5 is in early planning, and that "if you need a robot, you shouldn't wait." (read directly: https://discourse.openrobotics.org/t/turtlebot-4-and-irobot/51455) A US reseller lists the standard model at 2,575.00 including tariffs, "re-stocking soon"; launch prices in 2022 were 1,850 and 1,195 for the Lite. (search summary: https://www.robotshop.com/products/clearpath-robotics-turtlebot-4-mobile-robot)

Verdict. The best real-to-simulator match of any robot here (the same lidar and camera are modelled), and wheels give clean odometry. It is not legged, and it is at the end of its sales life.

Confidence: high on specifications and supply status; medium on price.

## Candidate 10: TurtleBot3 Burger and Waffle Pi (wheeled baseline)

Facts. Raspberry Pi 4; LDS-02 360-degree lidar; 3-axis gyroscope and accelerometer; Dynamixel wheel servos; 11.1 V 1800 mAh battery. Burger: 1 kg, 0.22 m/s, 2.5 hours, no camera. Waffle Pi: 1.8 kg, 0.26 m/s, 2 hours, Raspberry Pi Camera v2.1 (colour only, no depth). (read directly: https://emanual.robotis.com/docs/en/platform/turtlebot3/features/)

Simulator. The maker's turtlebot3_simulations packages are released for ROS 2 Jazzy with the current Gazebo ("Gazebo Sim", Harmonic), version 2.3.7 dated 2025-06-27. (search summary: https://index.ros.org/p/turtlebot3_simulations/ ; https://docs.ros.org/en/jazzy/p/turtlebot3_gazebo/__CHANGELOG.html ; https://discourse.openrobotics.org/t/tb3-new-turtlebot3-examples-are-here/43239) The TurtleBot3 is the most widely modelled small robot in simulators generally. (from memory; not checked per simulator today)

Price. A 2026 price guide gives 783.50 for the Burger and 1,933.61 for the Waffle Pi. (search summary: https://grabarobot.com/blog/robotis-turtlebot-dynamixel-price-guide-2026/)

Verdict. The cheapest robot with a maintained simulator that matches it, and still in production. No depth camera, no legs.

Confidence: high on specifications; medium on price and simulator release state.

## Summary table

| Robot | Legs | Lidar | Depth camera | Programmable on stock software | Robot description file | Simulator that already ships it | Price with computer |
|---|---|---|---|---|---|---|---|
| Hiwonder ROSpider | 6 | 2-D, in every kit | 0.3 to 3 m, Standard kit and up | yes, step-counted command | vendor zip on Google Drive | none | 1,190 to 2,450 |
| MangDang Mini Pupper 2 | 4 | 2-D, 119 extra | none | yes, velocity command | in vendor repository | vendor Gazebo package only | 649, sold out |
| MangDang Mini Pupper 4+ | 4 | optional, model unknown | none | yes, velocity command | in vendor repository | vendor MuJoCo and Gazebo | about 300 to 400, Kickstarter |
| Unitree Go2 EDU | 4 | 3-D | yes (EDU only) | yes | maker repository | MuJoCo Menagerie, Isaac Lab, maker's MuJoCo; no stock gait in any | about 14,000 |
| Unitree Go2 Air / Pro | 4 | 3-D | none | only through an unofficial Wi-Fi project | same | same | 1,600 / 2,800 |
| Petoi Bittle X V2 | 4 | none | none | serial commands | community only | none | 239 to 351 |
| Hiwonder JetHexa | 6 | 2-D | yes | yes, ROS 1 only | vendor | vendor Gazebo (ROS 1) | 675 to 1,088 |
| Hiwonder PuppyPi Pro | 4 | 2-D | none | yes | vendor | none confirmed | 830 to 1,280 |
| Hiwonder MechDog | 4 | none | none | microcontroller only | none | none | 300 to 570 |
| TurtleBot 4 | wheels | 2-D | yes | yes | maker | official Gazebo | about 2,575, end of stock |
| TurtleBot3 Burger | wheels | 2-D | none | yes | maker | official Gazebo | about 784 |

## Numbers a simulator would have to reproduce to stand in for the ROSpider

Collected from the ROSpider section so they can be handed to whoever configures a simulator.

- 2-D lidar: one horizontal plane, 360 degrees, 450 to 500 readings per rotation, 10 rotations per second, range 0.02 or 0.03 m to 12 m, error 10 to 30 mm.
- Depth camera: 640x400 (or 320x240), 71 by 46 degrees, valid depth only between 0.30 and 3.00 m, 5 to 15 frames per second, about 8 mm error at 1 m.
- IMU: 6-axis (QMI8658).
- Body: 18 leg joints plus a 6-joint arm; one gait step per second; stride up to 65 mm; walking in any direction without turning.
- Self-motion: no wheel odometry; expect drift.

## Not checked

- Whether the ROSpider ships with the LD19 or the STL-19P lidar, and whether its depth camera is made by Orbbec or Deptrum. The vendor's pages disagree.
- Whether the ROSpider accepts a standard velocity command topic (cmd_vel), and whether it publishes joint angles as a ROS topic. Neither is named in the pages read.
- Whether the ROSpider's vendor Gazebo model walks, and which Gazebo version it targets. The zip was not downloaded.
- The address of the ROSpider's claimed public code repository.
- The ROSpider's real battery life, walking speed, odometry drift and noise. No independent measurement exists that I could find.
- Whether the arm really is in every ROSpider kit.
- The ROSpider manual read is the "Jetson Nano version"; manuals for other computers may differ.
- The Mini Pupper 2's IMU model, real battery life, camera frame rate, and which Gazebo version its Humble branch uses.
- Whether the Mini Pupper 2 will be restocked.
- Mini Pupper 4: the Kickstarter page itself (the site refused automated reading), delivery date, final prices per variant, lidar model, battery life.
- Unitree's own developer documentation (the site returned an empty page): the exact sport-mode function names, velocity limits and state message rate; what "partial" programming access on the Go2 X means; the EDU's price.
- STL-06P and Unitree L2 lidar figures, TurtleBot prices, Isaac Lab task names and the TurtleBot3 simulator release state come from search summaries; the pages were not opened.
- Whether Webots, Isaac Sim or other simulators ship TurtleBot3 or TurtleBot 4 models today.
- LDS-02 (TurtleBot3) and RPLIDAR A1M8 (TurtleBot 4) scan rates.
- A 2024 student report on the JetHexa (https://tjdwill.github.io/_downloads/5f5f708351b488e0ae83e032a5ff6080/jethexa_reports.pdf) could not be read: no PDF reader is installed on the workstation and nothing was installed for this check.
- Whether the workstation's firewall would pass ROS 2's own network traffic from a robot. Nothing was tested; no robot is on hand.
- That ROS 2 Humble has no system packages for Ubuntu 24.04, and that a pure-Python websocket client for ROS exists (roslibpy with rosbridge). Both are from memory.
