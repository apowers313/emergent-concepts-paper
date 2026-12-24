# Environments for egocentric perception experiments: the options

State of the field on 2026-12-15.

This document compares the set-ups in which the concept learner could be tested with egocentric perception,
meaning a view that moves with the agent instead of a map seen from above. It ranks five options, says what
to do first, lists what was rejected and why, and ends with the questions only the author can answer.

How to read the claims. Nothing described here was installed, downloaded or run. "Runs here" always means
that the published requirements match the workstation; it is never the result of a trial. Each claim is
followed by the web address it was read from. "Not tried", "unverified", "estimate" and "arithmetic" mean
exactly that. Longer notes on every candidate are in the numbered files beside this one.

Words used throughout:

- Closed loop: the learner's action changes what it senses next. Open loop: a recording is played back and
  the learner can only watch.
- Tick: one step of an experiment, that is one action (or one recorded frame) and one observation.
- Floating sensor: an agent that is only a camera and a lidar, moved through the scene by a fixed amount per
  action, with no simulated legs.
- 2-D lidar: a spinning laser that returns one ring of distances in a horizontal plane. Depth camera: a
  camera whose pixels are distances.
- Mesh: a surface made of triangles, usually with photographs as its texture. A scan of a room is delivered
  as a mesh.
- Robot description file: a file in the URDF format listing a robot's links, joints and sensors, which
  simulators can import.
- The workstation: Ubuntu 24.04, one NVIDIA GeForce RTX 4070 SUPER with 12 GB of video memory, NVIDIA driver
  580.178.04, Python 3.10 to 3.12, the uv package tool, no root access, and no Docker, Conda or ROS (the Robot
  Operating System). The login account is not in the `dialout` or `video` groups, so a lidar or camera
  plugged into a USB port would not be readable. (read from the machine today)

## The answer

No single environment is real, lets the learner act, repeats exactly and has things moving in it, so the
choice is a ladder of five set-ups rather than one pick. Ranked for use on this workstation: (1) a scan of a
real room loaded into MuJoCo, an open-source physics library installed with pip, in which the learner drives
a floating sensor and later a legged body, and in which pushable objects, doors and self-moving things are
added to the scan; it is the only closed-loop option in a real place that installs with pip alone, documents
exact repeatability and gives a simulated 2-D lidar and depth camera that see the true scanned surface. (2) Replay
of recordings made by real robots in real homes (Robot@Home2 and OpenLORIS-Scene, both open downloads with a
depth camera and a 2-D lidar): the most real data obtainable today and the cheapest start, but the learner
cannot act. (3) The author's own home captured with a lidar iPhone or iPad, first as recorded walks at robot
height and then as a scanned mesh placed inside the simulator of option 1. (4) Habitat-Sim with the HM3D
library of 1,000 scanned buildings: the widest choice of real places and a ready-made discrete agent, but the
tool was archived in October 2026, has no pip install, and nothing in its scans moves. (5) The physical robot
(Hiwonder ROSpider) walking in the home: the most real and the destination, but live it gives neither
repeatable runs nor ground truth, so it enters first as a recording device. I would start with option 2 and
follow at once with option 1, because both wait on the same missing piece (the learner has no input module
for depth images or lidar scans yet) and option 2 shapes that piece against real sensor data instead of
perfect simulated rays; then put the author's own home into option 1, and bring in the robot last.

## Comparison

| Rank | Option | How it models the real world | Can the learner act | What it costs | Biggest weakness |
|---|---|---|---|---|---|
| 1 | A scanned real room inside MuJoCo, with a floating sensor and added moving objects | The geometry is a scan of a real room; everything that moves is added by hand | Yes | No money, no root. Work: an adapter, a mesh conversion step, hand-built moving objects | The lively part of the world is synthetic; colour images are weak |
| 2 | Replay of recordings made by real robots in real homes | Real sensor recordings of real places | No | No money, no root. 14 to about 100 GB of downloads, one reader per dataset | No acting, nothing responds, each sequence lasts minutes |
| 3 | The author's own home, captured with a lidar phone | Recordings and a scan of the place the robot will live in | No for the recordings; yes once the scan sits inside option 1 | A lidar iPhone Pro or iPad Pro, free apps, half a day to three days of clean-up (estimate) | Needs the device; a home scan is private data; a hand is not a gait |
| 4 | Habitat-Sim with scanned buildings (HM3D, Replica) | Scans of up to 1,000 real buildings | Yes | No money. A user-space package tool that is not installed; the full HM3D set needs an academic application | Archived tool, unproven install, nothing in a scan moves |
| 5 | The physical robot at home (Hiwonder ROSpider), recorded and replayed | It is the real world | Yes, on wall-clock time only | About 1,190 to 1,500 US dollars; recordings or a small bridge instead of ROS on the workstation | No repeatable live runs, no ground truth, about 3,600 ticks per battery charge |

The same five options against the nine things the experiment harness needs:

| Harness need | 1. Scan in MuJoCo | 2. Robot recordings | 3. Own home | 4. Habitat-Sim | 5. Physical robot |
|---|---|---|---|---|---|
| 1. Egocentric sensors | Depth and 2-D lidar by exact rays, motion sensor, joint angles; colour weak | Real colour, depth, 2-D lidar; odometry in one set | Phone colour, lidar depth, pose, motion sensor; then as option 1 | Colour and depth; lidar only by slicing a 360-degree depth image; no motion sensor | Real 2-D lidar, depth camera, motion sensor |
| 2. Small discrete action set | Yes, written in the adapter | No; only logged self-motion | No for recordings; yes in the scan | Yes, built in | Yes, the vendor's step command |
| 3. Stepped from Python, one tick at a time | Yes, a library | Yes, a file reader | Yes | Yes, a library | No; a tick is one gait step of about 1 second |
| 4. Same run twice gives the same bytes | Documented for physics and rays; rendered colour unmeasured | Yes, by construction | Yes for recordings; as option 1 for the scan | Not documented; must be measured | Live no; recordings yes |
| 5. Things move on their own, things respond | Only what is added by hand | People move in some sets; nothing ever responds | Recordings hold whatever happened at home; the scan is frozen | Scans are frozen; objects can be added | Both, richly, and uncontrolled |
| 6. Ground truth kept for scoring | Exact for the agent and added objects; none for things inside the scan | Object labels in one set, robot path in another, full object poses in a third | Phone pose track only; as option 1 in the scan | Agent pose; object labels for 216 buildings | None; only estimates from the robot's own map or printed markers |
| 7. Tens of thousands of ticks | Unlimited; cost per tick not measured | Only by chaining short sequences | As long as the author records; unlimited in the scan | Unlimited; thousands of frames per second claimed | About 8 battery charges for 30,000 ticks |
| 8. Path to the robot | Strong: robot description import, quadruped models, ray lidar | Two sets carry the ROSpider's sensor types | The same rooms the robot will walk in | Weak: no lidar model, body is a sliding cylinder | It is the robot |
| 9. Licence and access | Apache 2.0; each scene has its own terms | Open for the main two; email and licence for a third | Own data | Code MIT; full HM3D needs an application | A purchase |
| Runs here without root | Yes by published requirements; not tried | Yes, pip readers; not tried | Yes, files only | Only through a new user-space tool; not tried | Recordings yes; live control needs a bridge |

One fact applies to every row. The experiment platform's own small 3-D test room already produces depth
images, point clouds and poses, but its header states that no learner input module consumes them, so the
platform refuses a learning run with it and only records. Every option below therefore starts with the same
work: an input module that turns depth images and lidar scans into the features the learner tracks. That
test room's adapter is written as the template for any external simulator.
(read locally: /home/apowers/Projects/knitwork/src/harness/gym_sim3d.py)

## Option 1 (rank 1): a scanned real room inside MuJoCo, seen by a floating sensor, with added moving objects

What you set up.
- MuJoCo, the open-source physics library from Google DeepMind, with `pip install mujoco` under Python 3.12.
  The current release is 4.1.0 (2026-12-01); version 4.0.0 removed Python 3.10 support; the licence is
  Apache 2.0. (https://mujoco.readthedocs.io/en/latest/changelog.html ,
  https://mujoco.readthedocs.io/en/stable/python.html)
- One scan of a real room as the scenery. Two published scans need no paperwork: the example building of the
  HM3D dataset (162 MB, served without an account from the dataset's public repository, academic
  non-commercial terms still apply) and the 18 Replica rooms (33.9 GB, no application, non-commercial
  research or education only). (https://github.com/matterport/habitat-matterport-3dresearch ,
  https://github.com/facebookresearch/Replica-Dataset ,
  https://raw.githubusercontent.com/facebookresearch/Replica-Dataset/main/LICENSE)
  Later the scenery becomes the author's own home (option 3).
- A floating sensor at robot height: one ring of rays for the 2-D lidar, a grid of rays for the depth
  camera, moved a fixed distance or angle per discrete action.
- Things that move, added beside the scan as ordinary simulated bodies: loose boxes and balls that can be
  pushed, a hinged door, a body that travels a seeded path by itself.
- Later a legged body in place of the floating sensor.

How it models the real world. The walls, furniture and clutter are the scanned surface of a real room, and
MuJoCo's rays are tested against the scan's own triangles, so the simulated lidar and depth camera see the
real shape of the place. (https://raw.githubusercontent.com/google-deepmind/mujoco/main/src/engine/engine_ray.c)
Everything that moves or responds is synthetic and placed by hand. Colour is at best the scan's texture.

What you get.
- Exact repeatability, in writing: "MuJoCo's simulation pipeline is entirely deterministic and
  reproducible", with the limit that this holds "within a single version, on the same architecture". The
  version must be pinned. (https://mujoco.readthedocs.io/en/stable/computation/index.html ,
  https://mujoco.readthedocs.io/en/stable/programming/simulation.html)
- A depth image and a lidar scan without any graphics card: a rangefinder attached to a camera "outputs one
  distance measurement for each pixel in the camera image". Motion sensors (accelerometer, gyroscope) and
  joint angles come from the same engine. (https://mujoco.readthedocs.io/en/stable/XMLreference.html)
- The only option in which things respond to the agent inside a real place: a pushed box moves, a door
  swings.
- Ground truth for scoring in one data structure that the adapter simply does not pass to the learner.
- A route to legs. MuJoCo imports robot description files, its model collection has eight quadrupeds (none
  is a Mini Pupper, a Hiwonder robot or a hexapod), and a trained walking controller for the Unitree Go1
  quadruped is published as a file with a script that runs it in ordinary MuJoCo.
  (https://github.com/google-deepmind/mujoco_menagerie ,
  https://github.com/google-deepmind/mujoco_playground/tree/main/rss2025/mujoco_playground/experimental/sim2sim)
  The new Mini Pupper 4 comes with the vendor's own MuJoCo model including a simulated 2-D lidar, but it is
  pinned to MuJoCo 3.7.0 and cannot share an environment with 4.x.
  (https://github.com/mangdangroboticsclub/mini-pupper-4-sim)

What it costs. No money, no root, no video card for physics and rays. The work is an adapter for the
platform, a scene preparation step, and the hand-built moving objects. Scene preparation: the published
scans are PLY or GLB files and MuJoCo reads STL, OBJ and MSH, so one conversion is needed; MuJoCo allows one
material per mesh, so colour takes more work than shape; and collisions use the convex hull of a mesh, so a
walking body (not a floating sensor) needs the scan split into convex pieces first, estimated at one to
three days. The Replica download script also calls a decompression tool (unpigz) that is not installed
here and would have to be swapped for gzip. (https://mujoco.readthedocs.io/en/stable/XMLreference.html ,
https://github.com/kevinzakka/obj2mjcf ,
https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md ,
https://github.com/facebookresearch/Replica-Dataset/blob/main/download.sh)

Serious weaknesses and what mitigates them.
- Nothing in the scan itself ever moves. Mitigation: the added bodies above. The honest limit is that the
  moving part of the world is then as artificial as a lab; only the place is real.
- Colour is weak. Mitigation later: the graphics-card version of MuJoCo (MuJoCo Warp) can draw a
  photographic reconstruction of a room behind simulated objects, but it supports only flat colour per
  point, its exact-repeat mode is off by default, and one independent 2026 study found it varying from run
  to run. Keep colour outside the byte-identical gate until measured.
  (https://mujoco.readthedocs.io/en/latest/mjwarp/index.html , https://arxiv.org/html/2607.13059v1)
- Fast-moving project: nine releases since August 2026. Mitigation: pin the version.

Fallbacks for the same idea. Genesis World (pip, Python 3.12, lidar and depth ray sensors with noise and
delay, built-in convex splitting, a documented mode that replays "bit-for-bit on a given machine" on the
processor) if MuJoCo disappoints; and a bare mesh ray caster (the Open3D library) if only a floating sensor
is ever needed. (https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/raycaster.html ,
https://genesis-world.readthedocs.io/en/latest/user_guide/assets/mesh_processing.html ,
https://genesis-world.readthedocs.io/en/latest/user_guide/configuration/initialization.html ,
https://www.open3d.org/docs/release/tutorial/geometry/ray_casting.html)

Not verified. That the HM3D or Replica files convert cleanly to a format MuJoCo loads; the cost of one tick
with a room-sized mesh; whether rendered colour images repeat byte for byte; whether the Mini Pupper and
ROSpider description files import without hand repair.

## Option 2 (rank 2): replay of recordings made by real robots in real homes

What you set up. Pip-installed readers and a few open downloads, fed to the learner one frame per tick by a
small new adapter. The platform already replays its own recorded runs open loop; reading an outside dataset
is new work. (read locally: /home/apowers/Projects/knitwork/src/harness/stream_replay.py) Start with two
small sets and keep two more in reserve.

- Robot@Home2: a wheeled robot driven through five real apartments (36 rooms) with four depth cameras
  (320 by 240 pixels, together 180 by 58 degrees) and a 2-D laser scanner. 81 sequences, about 75 minutes,
  more than 18,000 laser scans and 69,000 colour-and-depth images; about 1,900 objects in 157 categories
  labelled by hand, with per-pixel object and room labels on the images. The laser sits 0.31 m above the
  floor, close to a small robot's; the cameras sit at 1.045 m. Version 2.1.0 (2024-04-04) is 14.2 GB,
  licence CC BY 4.0, with a Python toolbox (`pip install robotathome`). (https://zenodo.org/records/10928908 ,
  https://mapir.isa.uma.es/mapirwebsite/?p=2318 , https://github.com/goyoambrosio/RobotAtHome2)
- OpenLORIS-Scene: a wheeled service robot recorded repeatedly in a home (5 sequences), an office (7), a
  corridor (5), a cafe (2) and a market (3), 2,244 seconds in all. Colour and depth at 30 frames per
  second, a 2-D lidar at 40 scans per second, two motion sensors and wheel odometry at 20 readings per
  second: the same sensor types as the ROSpider. The robot's true path is supplied for scoring. The places
  change between visits because of "human activities, day-night shifts and other factors". Open download,
  one archive per place, about 88 GB compressed for all recordings, licence CC BY-ND 4.0.
  (https://lifelong-robotic-vision.github.io/dataset/scene ,
  https://huggingface.co/datasets/shixuesong/openloris-scene , https://ar5iv.arxiv.org/html/1911.05603)
- In reserve, for a legged body with logged commands: GrandTour, an ANYmal quadruped walked through 49
  missions of 3 to 7 minutes with depth cameras, lidars, joint angles and the operator's velocity command.
  Open, one mission at a time (the whole set is 2.68 TB); mostly outdoors; its two licence statements
  disagree (CC BY-SA 4.0 on the project page, MIT on the download page).
  (https://arxiv.org/html/2602.18164 , https://huggingface.co/datasets/leggedrobotics/grand_tour_dataset ,
  https://grand-tour.leggedrobotics.com)
- In reserve, for full ground truth with things that move: Aria Digital Twin, about 400 minutes from
  glasses worn in one apartment and one office room, with the identity and position of 398 objects in every
  frame, 74 of them picked up and moved by people. Head height, rooms staged inside company offices, an
  email address and a non-commercial research licence required.
  (https://www.projectaria.com/datasets/adt/ , https://www.projectaria.com/datasets/adt/license/)

How it models the real world. It is the real world: real sensors, real noise, real lived-in rooms. Nothing
is rendered.

What you get. The fastest contact with real depth and lidar data, with no install risk: the readers are
pure Python packages and need no video card. (https://pypi.org/project/rosbags/ ,
https://pypi.org/project/projectaria-tools/) Byte-identical replay comes free. Robot@Home2 supplies object
labels for scoring; OpenLORIS-Scene supplies self-motion, which can be handed to the learner as a stand-in
for the action it did not choose.

What it costs. Downloads of 14 GB (Robot@Home2) and roughly 90 GB (OpenLORIS-Scene), and one reader each.

Serious weaknesses and what mitigates them.
- The learner cannot act, and nothing ever responds to it. No recording escapes this. Mitigation: none
  inside this option; it is why option 1 follows immediately.
- Little moves on its own. The Robot@Home2 apartments are static while recorded. Mitigation: the
  OpenLORIS-Scene places change between visits, and Aria Digital Twin has 74 objects carried about.
- Runs are short. Robot@Home2 is about 18,000 laser scans in total, about 220 per sequence on average;
  OpenLORIS-Scene is about 22,000 ticks at ten ticks per second (both arithmetic). Tens of thousands of
  ticks means chaining sequences, never one continuous run. Mitigation: HuRoN, 75 hours from a wheeled robot
  with a 2-D lidar in occupied university buildings (licence MIT), if long exposure to one place matters; it
  has no depth camera and its images are deliberately small.
  (https://sites.google.com/view/sacson-review/huron-dataset)

Not verified. Whether Robot@Home2 stores odometry, robot positions or driving commands (its pages say only
that position "can be accurately estimated from the sequence of 2D scans"); its sensor rates; whether people
are visible in the OpenLORIS-Scene home sequences; the download size of Aria Digital Twin.

## Option 3 (rank 3): the author's own home, captured with a lidar phone

What you set up. One device, two products.
- The device: an iPhone Pro (12 Pro or later) or an iPad Pro with a lidar sensor. Standard iPhones have
  none. (https://support.apple.com/en-gb/guide/ipad/aside/ipad8a95fdc0/ipados)
- Product one, recorded walks: carry the phone through the home 15 to 25 cm above the floor and replay the
  recording open loop, exactly as in option 2. The free app Stray Scanner stores colour images, lidar depth
  frames with confidence maps, the camera position for every frame, the camera calibration and motion-sensor
  readings as files; its privacy label says no data is collected. (https://apps.apple.com/app/id1557051662)
- Product two, a scanned mesh: the free open-source RTAB-Map app maps the rooms on the device and exports a
  textured mesh as OBJ or PLY, again with no data collected. That mesh becomes the scenery of option 1.
  (https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365 ,
  https://github.com/introlab/rtabmap/releases/tag/0.24.2)

How it models the real world. It is the place the robot will later walk in. The recorded walks contain
whatever happens there (people, pets, doors, daylight); the scan is a frozen moment.

What you get. The one environment that can later be compared like for like with the robot: the same rooms
once as a phone recording, once as a simulated twin, once through the robot's own sensors. It also answers,
for almost nothing, what a home looks like from 20 cm above the floor.

What it costs. The device if the author does not own one; two free apps; clean-up of the mesh estimated at
half a day to three days (unverified).

Serious weaknesses and what mitigates them.
- The scan is frozen. Mitigation: the same added bodies as option 1; the recorded walks supply real
  household motion, open loop.
- A scan of one's home is private data. Mitigation: use the two apps above, which process on the phone.
  Scaniverse, the other free scanning app, lists location, email address and user content as data linked to
  the user and relies on its servers for part of the processing; Polycam is paid for most export formats.
  (https://apps.apple.com/us/app/scaniverse-3d-scanner/id1541433223 , https://poly.cam/pricing)
- A hand is not a gait, and a phone's lidar is not the robot's depth camera. Mitigation: none before the
  robot exists; afterwards the robot can make the scan itself with the same mapping software, which has a
  ROS 2 package (untested). (https://index.ros.org/r/rtabmap_ros/)
- No ground truth for the objects in the home, only the phone's own position track.

Not verified. Whether the author owns a lidar device; the clean-up estimate; how well a phone scan survives
conversion into MuJoCo; that Stray Scanner's files are easy to read from Python.

## Option 4 (rank 4): Habitat-Sim with scanned buildings

What you set up.
- Habitat-Sim, Meta's indoor simulator: a library with Python bindings that renders scans of real buildings
  and simulates rigid bodies. The default agent already has the wanted action set: forward 0.25 m, turn
  left 10 degrees, turn right 10 degrees, all configurable.
  (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md ,
  https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/src_python/habitat_sim/agent/agent.py)
- Scenes: the HM3D example building (no account), the Replica rooms (33.9 GB, no application), then the full
  HM3D set of 1,000 scanned homes, shops and civic buildings, 216 of them with object labels.
  (https://aihabitat.org/datasets/hm3d/ , https://aihabitat.org/datasets/hm3d-semantics/)
- A 2-D lidar stand-in: one row of the simulator's 360-degree depth image (an inference, not tried).

How it models the real world. Scans of real buildings, in far greater number and variety than any other
option, with their photographed colour.

What you get. Many different real homes with no scanning work, a ready discrete agent and a walkable-area
map per building, and the lowest tick cost found: the project claims "several thousand frames per second"
on a single thread. (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)

What it costs.
- A new tool on the workstation. There is no Linux pip package. The ready-made builds are conda packages:
  version 0.3.3 for Python 3.9, and builds dated 2026-10-25 and 2026-10-26 for Python 3.10 and 3.11,
  including a headless variant with physics. Installing them needs a user-space conda tool such as
  micromamba, a single file that needs no root but is not installed. A build from source is blocked: its
  instructions install graphics headers with `sudo apt` and those headers are absent here.
  (https://api.anaconda.org/package/aihabitat/habitat-sim ,
  https://api.anaconda.org/package/aihabitat-nightly/habitat-sim ,
  https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html ,
  https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/BUILD_FROM_SOURCE.md)
- An application for the full scene set: a Matterport account, an access request and a token, under a
  licence for academic non-commercial use that asks for name, email address and academic institution.
  (https://matterport.com/habitat-matterport-3d-research-dataset ,
  https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data)

Serious weaknesses and what mitigates them.
- The tool is finished, not living. The repository is archived (read-only) and its notice says that beyond
  version 0.3.4 it receives no maintenance from Meta. Mitigation: none; accept a frozen tool or skip the
  option. (https://api.github.com/repos/facebookresearch/habitat-sim)
- Nothing in a scan moves. Mitigation: loose rigid objects can be dropped into any scene; working doors and
  drawers exist only in ReplicaCAD, an artist's remake of one scanned apartment (157 MB, CC BY 4.0), not in
  the scans. (https://aihabitat.org/datasets/replica_cad/)
- Repeatability is not documented. A maintainer wrote that the random seed "doesn't influence rendering"
  without a noise model, which is encouraging but is not a promise of identical bytes. Mitigation: measure
  it before relying on it. (https://github.com/facebookresearch/habitat-sim/issues/1383)
- Weak path to the robot: no lidar model, no motion sensor, the body is a sliding cylinder.

If the install fails. The ReplicaCAD apartment also loads in ManiSkill 3, a maintained pip-installed
simulator, which gives up scans altogether and has no lidar.
(https://maniskill.readthedocs.io/en/latest/user_guide/datasets/scenes.html)

Why it ranks below option 1. It beats option 1 only on the number of real buildings and on colour. It loses
on maintenance, install risk, documented repeatability, lidar and the path to the robot. Take it if the
experiments need many different homes; otherwise option 1 covers the same ground with a living tool.

Not verified. That the conda builds install and render on Ubuntu 24.04 with driver 580; byte-identical
output; the lidar stand-in; whether an applicant without an academic institution is granted HM3D access.

## Option 5 (rank 5): the physical robot in the author's home, recorded and replayed

What you set up.
- A Hiwonder ROSpider, an 18-servo six-legged robot on sale since February 2026, in the Standard kit or
  above (the Starter kit has no depth camera): 1,189.99 US dollars with a Raspberry Pi 5, 1,499.99 with a
  Jetson Orin Nano Super. It carries a 360-degree 2-D lidar (10 rotations per second, range to 12 m), a
  structured-light depth camera (640 by 400 pixels, 71 by 46 degrees, valid from 0.30 to 3.00 m, 5 to 15
  frames per second) and a motion sensor. (https://www.hiwonder.com/products/rospider.json ,
  https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html ,
  https://wiki.hiwonder.com/projects/Aurora930-Pro/en/latest/docs/1.Introduction_to_Depth_Camera.html)
- Its stock walking command is already a discrete action: gait, stride, direction from 0 to 360 degrees,
  rotation, seconds per step (default 1) and number of steps. Forward, back, sideways, turn and stand map
  onto it directly, and the learner never touches a leg joint.
  (https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/2_Motion_Control_Course.html)
- Recording on the robot into a single file (the MCAP format of the ROS 2 recorder), copied to the
  workstation and read there with pip packages that need no ROS.
  (https://mcap.dev/guides/getting-started/ros-2 , https://pypi.org/project/mcap-ros2-support/)

How it models the real world. It does not model it. It is the robot in an ordinary home.

What you get. The real sensors, the real camera shake of a walking body, and a world in which people, pets
and doors move on their own and light objects respond to a push.

What it costs. The purchase; about one second per tick, so about 3,600 ticks per 60-minute battery charge
and more than eight charges of two to three hours each for a 30,000-tick run (arithmetic on vendor figures).

Serious weaknesses and what mitigates them.
- The same actions never give the same observations twice. Mitigation: record every run; a recording
  replays identically, so the platform's byte-identical gate runs on recordings only.
- A home has no ground truth. Mitigation, approximate only: the robot's position from its own lidar map, and
  printed marker tags on a few objects; both come from the same sensors the learner sees.
- Live control from the workstation normally assumes ROS 2 Humble installed with the system package manager,
  which needs root. Mitigation without root: record and copy files; or a small program on the robot that
  speaks a plain network socket; or a user-space ROS install (RoboStack), which is untested here.
  (https://robostack.github.io/GettingStarted.html)
- A ten-month-old product with no independent review. The vendor's pages disagree with each other on the
  lidar model, the maker of the depth camera and the units of the turn command, and no simulator ships a
  model of the robot: the vendor's simulation chapter shows the model in a viewer and plans arm motion, with
  no walking and no simulated sensors.
  (https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/10_Movelt_%26_Gazebo_Simulation.html)

The alternative body. The MangDang Mini Pupper 4 (a small four-legged robot whose crowdfunding campaign was
announced for 2026-12-15, reference price about 399 US dollars) is the opposite trade: the vendor publishes
a MuJoCo model with a simulated 2-D lidar, so it fits option 1 far better, but it is pre-release hardware
with no depth camera and an optional lidar. The Mini Pupper 2 is sold out.
(https://mangdang.store/products/mini-pupper-4.json ,
https://discourse.openrobotics.org/t/mang-dang-creators-of-the-mini-pupper-joins-the-osra-a-mini-pupper-4-giveaway/60843 ,
https://github.com/mangdangroboticsclub/mini-pupper-4-sim , https://mangdang.store/products/mp2)

Not verified. Whether the ROSpider is in stock; its odometry quality (the manual says only that it "relies
on the IMU"); real battery life; whether the Mini Pupper 4 campaign opened as announced and when it ships.

## What I would do first, and the ladder to the physical robot

The order differs from the ranking because the cheapest informative step comes first.

1. Build the missing input module for depth images and lidar scans, and feed it real recordings (option 2:
   Robot@Home2 and the OpenLORIS-Scene home sequences). Why first: it needs only pip packages and about
   100 GB of open downloads, it cannot fail to install, and it shapes the feature extractors against real
   sensor noise from the start, which is the author's stated preference. It shows whether tracked features
   survive real depth and lidar data when the whole view shifts with every move.
2. Move the same input module into option 1: a floating sensor in one published scan of a real room in
   MuJoCo, with a pushable box, a hinged door and one self-moving body. This is the first place the learner
   acts, the first with exact ground truth, and the one that satisfies the byte-identical gate in closed
   loop. Steps 1 and 2 share all their new platform code and can overlap.
3. Replace the published scan with the author's own home (option 3), and add recorded walks through it at
   robot height. From here on, simulator and reality describe the same rooms.
4. Put a legged body into the simulator in place of the floating sensor: the published Unitree Go1 walking
   controller first, then the body of the robot that will be bought.
5. Buy the robot. Use it first as a recorder in the same rooms (option 5), replaying its files exactly as
   in step 1, and compare them with the simulated twin from step 3. Only then close the loop on the robot.

Option 4 is a side branch, not a rung: take it only if the experiments need many different real homes, and
only after an afternoon's trial shows that it installs.

A free check exists before any of this, though it is not a real-world environment and is not offered as a
choice: the platform's grid-world adapter has a switch (`--partial-obs`) that swaps the whole-map picture
for a 7 by 7 block of cells seen from the agent's position. It would show what breaks when the view moves
with the agent, with no new software. It was not run for this document.
(read locally: /home/apowers/Projects/knitwork/tools/run.py)

## Rejected candidates

Simulators and renderers.
- NVIDIA Isaac Sim 6.2 and everything built on it (OmniGibson with BEHAVIOR-1K, Isaac Sim's neural
  reconstruction of real places, World Labs Marble scenes, UrbanVerse): the best lidar and depth camera
  models found, but the published minimum is 16 GB of video memory and the tested driver is 595; this
  machine has 12 GB and driver 580, and changing a driver needs root. Revisit on a larger or rented machine.
  (https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- Isaac Lab 3.0 on the Newton physics engine without Isaac Sim, and Newton alone: installable by their
  published requirements, but no way to load a scanned building was found, Newton has no lidar sensor, and
  it ships breaking changes every month.
  (https://isaac-sim.github.io/IsaacLab/v3.0.0/source/isaaclab/installation.html ,
  https://newton-physics.github.io/newton/latest/concepts/sensors.html)
- Scanned buildings inside older Isaac Sim (NaVILA-Bench, ViPlanner) and VR-Robo: pinned to 2024 versions
  that list Ubuntu 20.04 and 22.04 only, unchanged since 2025.
  (https://raw.githubusercontent.com/yang-zj1026/NaVILA-Bench/main/README.md)
- Habitat-GS (Habitat-Sim extended with photographic room reconstructions and animated people): active, but
  a source build that needs headers this machine lacks, a registration licence for organisational use,
  walkable areas drawn by hand, and no statement on repeatability. Worth watching.
  (https://raw.githubusercontent.com/zju3dv/habitat-gs/main/LICENSE)
- Photographic rendering for option 1 (MuJoCo Warp's reconstruction renderer, the GS-Playground preview, the
  Genesis Nyx renderer): a later colour upgrade, not a first choice; none documents byte-identical images.
  (https://mujoco.readthedocs.io/en/latest/mjwarp/index.html)
- ManiSkill 3 with the ReplicaCAD apartment: installs with pip and its furniture responds, but it is an
  artist's model with no lidar and no discrete navigation agent. Kept only as the fallback in option 4.
  (https://maniskill.readthedocs.io/en/latest/user_guide/concepts/sensors.html)
- AI2-THOR, MolmoSpaces, the HSSD homes, the walking people of Habitat 3.0 (who live in HSSD homes),
  InternUtopia, InteriorGS: hand-modelled or generated homes, not real places.
  (https://raw.githubusercontent.com/allenai/molmospaces/main/README.md)
- ThreeDWorld: graphics-card rendering needs a display server started by root; last release 2024-05.
  (https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/server.md)
- iGibson 2.2: last release 2023-02, written for Python 3.8, compiles against headers absent here.
  (https://github.com/StanfordVL/iGibson/releases)
- Matterport3D Simulator: real photographs, but the agent jumps about 2 m between photo points, install is
  by Docker, the data needs an academic agreement, and the last commit is from 2021.
  (https://raw.githubusercontent.com/peteanderson80/Matterport3DSimulator/master/README.md)
- Gazebo: a separate application whose sensor data arrives as messages on other threads; its normal install
  needs root. (https://gazebosim.org/api/sim/10/python_interfaces.html)
- Webots: every range sensor depends on rendering, and rendering on the graphics card without a display is
  unresolved here. (https://raw.githubusercontent.com/cyberbotics/webots/master/docs/reference/lidar.md)
- CoppeliaSim: the free edition is only for students and teachers of schools and universities.
  (https://www.coppeliarobotics.com/)
- O3DE: its robotics add-on needs ROS 2 from system packages.
  (https://docs.o3de.org/docs/user-guide/interactivity/robotics/project-configuration/)
- PyBullet: near-stagnant (3.2.7, January 2025) and offers nothing MuJoCo lacks.
  (https://pypi.org/project/pybullet/)
- Drake: runs here, but has no lidar class and needs more building than MuJoCo.
  (https://drake.mit.edu/doxygen_cxx/group__sensor__systems.html)
- The Mini Pupper 2 vendor simulation: built on a retired simulator (Gazebo Classic), installed with
  `sudo apt` on Ubuntu 22.04, and its default world is an empty room of brick walls. Take its robot
  description file only.
  (https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/pc_install.sh ,
  https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_simulation/worlds/mini_pupper_home.world)
- GaussGym: depends on NVIDIA Isaac Gym, which NVIDIA no longer supports; no commit since 2025-10.
  (https://developer.nvidia.com/isaac-gym)
- DISCOVERSE, SplatSim, RoboGSim, LucidSim, Vid2Sim, NeRF2Real, NavGSim, ReaDy-Go, Image2Sim: robot-arm
  only, no released code, generated images, or very small research code; none adds to option 1.
  (https://github.com/TATP-233/DISCOVERSE)
- ViZDoom, MiniWorld, Animal-AI, block-world games (Craftium, MineStudio): not the real world. ViZDoom is
  the cheapest way to get perspective and depth if an artificial stepping stone is ever wanted.
  (https://pypi.org/project/vizdoom/)
- Street-scale simulators (CARLA 1.0, MetaDrive, MetaUrban, UnrealZoo, HUGSIM, AlpaSim): a car's viewpoint
  at street scale; CARLA 1.0 recommends 16 GB of video memory and AlpaSim expects Docker.
  (https://raw.githubusercontent.com/carla-simulator/carla/HEAD/README.md)
- Learned video world models (Navigation World Models, NVIDIA Cosmos, Google Genie): the picture is a
  network's guess with no lasting objects and no ground truth. (https://github.com/facebookresearch/nwm)

Scene datasets and capture services.
- Matterport3D and ScanNet++: gated more tightly than HM3D (an academic institution and principal
  investigator; handwritten signatures of requester and supervisor).
  (http://kaldir.vc.cit.tum.de/matterport/MP_TOS.pdf ,
  https://scannetpp.mlsg.cit.tum.de/scannetpp/static/scannetpp-terms-of-use.pdf)
- Gibson scans: gated by a web form, and HM3D covers the same need.
  (https://raw.githubusercontent.com/StanfordVL/GibsonEnv/master/gibson/data/README.md)
- ARKitScenes: one subset alone is 623 GB, there is no motion-sensor data, and the rooms are static.
  (https://raw.githubusercontent.com/apple/ARKitScenes/main/DATA.md)
- 3RScan and MultiScan (real rooms scanned in more than one state): the raw material for a door that is
  open in one episode and shut in the next, but known here only from search summaries and not checked for
  loading in any simulator. (https://github.com/WaldJohannaU/3RScan)
- Wanderland (captured outdoor walking spaces): gated, static, and its simulator is not confirmed released.
  (https://github.com/ai4ce/wanderland)
- Polycam and Matterport capture: paid and processed on the vendor's servers; free on-device apps do the
  job. (https://poly.cam/pricing)

Recorded datasets.
- Cameras on adult heads (Ego4D, Ego-Exo4D, EPIC-KITCHENS-100, HD-EPIC, Nymeria, Aria Everyday Activities,
  Aria Gen 2 Pilot, EgoLife, Visual Experience Dataset, Egocentric-10K, Xperience-10M): head height, no
  logged commands, mostly colour only, and hundreds of gigabytes to terabytes each.
  (https://ego4d-data.org/docs/start-here/)
- HOT3D: a table-top motion-capture studio, the kind of lab setup the author wants to avoid.
  (https://www.projectaria.com/datasets/hot3d/)
- Cameras on infant heads (BabyView, SAYCam): access only for investigators whose institution signs the
  host's agreement; BabyView also restricts which AI tools may open the videos.
  (https://babyview-project.github.io/access)
- EgoPet (cameras on pets): colour video only in 45-second clips, 250 GB, no licence stated.
  (https://www.amirbar.net/egopet/)
- Other robot recordings (SCAND, RECON, FrodoBots-2K, TartanDrive 2.0, CODa, MuSoHu, EgoWalk, NCLT, JRDB,
  TUM RGB-D, the MIT Stata Center set, four small quadruped position-estimation sets, and the combined
  navigation collections built from them): each lacks at least one of indoor homes, a depth camera or 2-D
  lidar, logged self-motion, usable length, or a confirmed licence.
  (https://www.cs.utexas.edu/~xiao/SCAND/SCAND.html , https://huggingface.co/datasets/frodobots/FrodoBots-2K)
- LynxScenes, R-KNav, CoEgoGuide: announced in 2026 but not downloadable in full.
  (https://arxiv.org/abs/2610.18093)
- Recordings from cars (Argoverse 2, nuScenes, KITTI-360, comma2k19): the only real recordings where many
  independent movers carry identities and positions, but at car speed and street scale.
  (https://www.argoverse.org/av2.html)
- Recordings of hands and arms in real homes (Homes of New York, DROID): objects respond and the cause is
  logged, but there is no locomotion. (https://dobb-e.com/)
- TartanGround: synthetic. (https://tartanair.org/tartanground/)
- Real photographs joined into a graph the agent hops along (Active Vision Dataset, StreetLearn, Google map
  tiles): the first site returns "not found", the second is no longer distributed, and the third's terms
  forbid storing or analysing the images. Building such a graph from the author's own photographs gives a
  frozen, coarse world for the same visit that option 3's scan needs.
  (https://sites.google.com/view/streetlearn/dataset ,
  https://developers.google.com/maps/documentation/tile/policies)

Robots.
- Unitree Go2: only the EDU variant (sold by quote) is officially programmable; 15 kg; its lidar is 3-D, not
  the 2-D kind. (https://www.unitree.com/go2)
- Petoi Bittle X V2 and Hiwonder MechDog: no range sensor of any kind.
  (https://petoi.com/pages/robot-dog-bittle-x-technical-specifications ,
  https://www.hiwonder.com/products/mechdog.json)
- Hiwonder JetHexa: Ubuntu 18.04 and the retired first generation of ROS.
  (https://www.hiwonder.com/products/jethexa.json)
- Hiwonder PuppyPi: no depth camera and no sideways step. (https://www.hiwonder.com/products/puppypi.json)
- TurtleBot 4 and TurtleBot3: wheeled; the first is being sold until stock runs out, the second has no depth
  camera; both simulators install with the system package manager.
  (https://discourse.openrobotics.org/t/turtlebot-4-and-irobot/51455 ,
  https://emanual.robotis.com/docs/en/platform/turtlebot3/features/)
- Yahboom Muto RS (the ROSpider's direct competitor): every variant is marked sold out and no robot
  description file is mentioned. (https://www.yahboom.store/products/muto-rs)
- Other small legged kits (Yahboom DOGZILLA S2, Luwu XGO Lite3, Stanford Pupper v3, Open Duck Mini, Pollen
  Microduck): none has a depth camera; known here only from reseller listings (unverified).
  (https://github.com/YahboomTechnology/DOGZILLA)
- Cheap wheeled carriers, rented or remote robots (LeKiwi, OpenBot, Donkey Car, FrodoBots Earth Rovers,
  OffWorld Gym): no lidar or depth camera; the Earth Rovers are sold out and OffWorld Gym is offline.
  (https://shop.frodobots.com/ , https://github.com/offworld-projects/offworld-gym)
- A camera that only turns (Reachy Mini or a pan-tilt camera): the cheapest real closed loop, but rotation
  only and colour only. (https://github.com/pollen-robotics/reachy_mini)

## Questions only the author can answer

1. Do you own, or will you buy or borrow, an iPhone Pro (12 Pro or later) or an iPad Pro with lidar? Option 3
   depends on it.
2. Are you willing to scan and record your own home, given that the two recommended apps keep the data on
   the phone?
3. Do you have an academic affiliation to apply with? The full HM3D set, Matterport3D, ScanNet++ and the
   infant head-camera sets all ask for an institution. Without one, option 4 is limited to the example
   building and the Replica rooms.
4. May a user-space package tool (micromamba or pixi, one file in the home directory, no root) be installed
   on the workstation? Option 4 needs it; so does a user-space ROS install for live robot control.
5. Is a first experiment in which the learner cannot act acceptable, with the recorded self-motion given to
   it in place of its own action? That is what step 1 of the ladder assumes.
6. Must colour vision be part of the first experiments, or are depth and lidar enough to start? Options 1
   and 3 are strong on depth and lidar and weak on colour.
7. Must the byte-identical gate also cover colour images rendered on the graphics card, or only ray-based
   depth and lidar and recorded files? The first is unproven for every renderer here.
8. Which robot, and when: the ROSpider now (lidar plus depth camera, about 1,190 to 1,500 US dollars, no
   simulator model), or the Mini Pupper 4 when it ships (a vendor simulator model, no depth camera)? Is a
   depth camera on the robot essential?
9. Would you rent a machine with root and a larger graphics card, or ask an administrator for one change
   (a newer driver, graphics headers, or adding the account to the `dialout` and `video` groups)? That is
   what stands between this workstation and Isaac Sim, a Habitat-Sim source build, and USB sensors.
10. For scoring on real data, is approximate ground truth acceptable (the robot's position from its own
    map, marker tags on objects), or must the scoring side know every object exactly? Only the simulator
    options and Aria Digital Twin give the second.
11. Is an email address and a non-commercial research licence acceptable for Aria Digital Twin?

## Sources

Read locally on the workstation:
- /home/apowers/Projects/knitwork/src/harness/gym_sim3d.py (the platform's 3-D test room; record-only)
- /home/apowers/Projects/knitwork/src/harness/stream_replay.py (open-loop replay of a recorded stream)
- /home/apowers/Projects/knitwork/src/harness/gym_minigrid.py and /home/apowers/Projects/knitwork/tools/run.py
  (the agent-centred grid view and its `--partial-obs` switch)
- Machine facts: the commands `nvidia-smi`, `id`, `command -v`, and a listing of /usr/include

Option 1, a scanned room in MuJoCo:
- https://mujoco.readthedocs.io/en/latest/changelog.html
- https://mujoco.readthedocs.io/en/stable/python.html
- https://mujoco.readthedocs.io/en/stable/XMLreference.html
- https://mujoco.readthedocs.io/en/stable/computation/index.html
- https://mujoco.readthedocs.io/en/stable/programming/simulation.html
- https://raw.githubusercontent.com/google-deepmind/mujoco/main/src/engine/engine_ray.c
- https://pypi.org/pypi/mujoco/json
- https://github.com/google-deepmind/mujoco_menagerie
- https://github.com/google-deepmind/mujoco_playground/tree/main/rss2025/mujoco_playground/experimental/sim2sim
- https://github.com/kevinzakka/obj2mjcf
- https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- https://arxiv.org/html/2607.13059v1
- https://github.com/mangdangroboticsclub/mini-pupper-4-sim
- https://raw.githubusercontent.com/mangdangroboticsclub/mini-pupper-4-ros/main/src/mini_pupper_4_mujoco/README.md
- https://github.com/matterport/habitat-matterport-3dresearch
- https://github.com/facebookresearch/Replica-Dataset
- https://raw.githubusercontent.com/facebookresearch/Replica-Dataset/main/LICENSE
- https://github.com/facebookresearch/Replica-Dataset/blob/main/download.sh
- https://pypi.org/pypi/genesis-world/json
- https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/raycaster.html
- https://genesis-world.readthedocs.io/en/latest/user_guide/configuration/initialization.html
- https://genesis-world.readthedocs.io/en/latest/user_guide/assets/mesh_processing.html
- https://www.open3d.org/docs/release/tutorial/geometry/ray_casting.html
- https://pypi.org/pypi/open3d/json

Option 2, robot recordings:
- https://zenodo.org/records/10928908
- https://zenodo.org/records/7811795
- https://mapir.isa.uma.es/mapirwebsite/?p=2318
- https://github.com/goyoambrosio/RobotAtHome2
- https://lifelong-robotic-vision.github.io/dataset/scene
- https://huggingface.co/datasets/shixuesong/openloris-scene
- https://huggingface.co/api/datasets/shixuesong/openloris-scene
- https://raw.githubusercontent.com/lifelong-robotic-vision/OpenLORIS-Scene/master/download.md
- https://ar5iv.arxiv.org/html/1911.05603
- https://arxiv.org/html/2602.18164
- https://grand-tour.leggedrobotics.com
- https://huggingface.co/datasets/leggedrobotics/grand_tour_dataset
- https://huggingface.co/api/datasets/leggedrobotics/grand_tour_dataset
- https://www.projectaria.com/datasets/adt/
- https://www.projectaria.com/datasets/adt/license/
- https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset
- https://pypi.org/project/projectaria-tools/
- https://sites.google.com/view/sacson-review/huron-dataset
- https://pypi.org/project/rosbags/

Option 3, the author's own home:
- https://support.apple.com/en-gb/guide/ipad/aside/ipad8a95fdc0/ipados
- https://apps.apple.com/app/id1557051662
- https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365
- https://github.com/introlab/rtabmap/releases/tag/0.24.2
- https://index.ros.org/r/rtabmap_ros/
- https://api.anaconda.org/package/robostack-humble/ros-humble-rtabmap
- https://apps.apple.com/us/app/scaniverse-3d-scanner/id1541433223
- https://nianticspatial.com/products/scaniverse
- https://poly.cam/pricing

Option 4, Habitat-Sim:
- https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md
- https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/BUILD_FROM_SOURCE.md
- https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md
- https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/src_python/habitat_sim/agent/agent.py
- https://aihabitat.org/docs/habitat-sim/habitat_sim.sensor.html
- https://github.com/facebookresearch/habitat-sim/issues/1383
- https://github.com/facebookresearch/habitat-sim/releases
- https://api.github.com/repos/facebookresearch/habitat-sim
- https://api.anaconda.org/package/aihabitat/habitat-sim
- https://api.anaconda.org/package/aihabitat-nightly/habitat-sim
- https://pypi.org/pypi/habitat-sim/json
- https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html
- https://aihabitat.org/datasets/hm3d/
- https://aihabitat.org/datasets/hm3d-semantics/
- https://matterport.com/habitat-matterport-3d-research-dataset
- https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data
- https://aihabitat.org/datasets/replica_cad/
- https://huggingface.co/datasets/ai-habitat/ReplicaCAD_dataset
- https://maniskill.readthedocs.io/en/latest/user_guide/datasets/scenes.html

Option 5, the physical robot:
- https://www.hiwonder.com/products/rospider.json
- https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html
- https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/2_Motion_Control_Course.html
- https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/5_Mapping_and_Navigation_Course.html
- https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/10_Movelt_%26_Gazebo_Simulation.html
- https://wiki.hiwonder.com/projects/Aurora930-Pro/en/latest/docs/1.Introduction_to_Depth_Camera.html
- https://mcap.dev/guides/getting-started/ros-2
- https://pypi.org/project/mcap-ros2-support/
- https://robostack.github.io/GettingStarted.html
- https://mangdang.store/products/mini-pupper-4.json
- https://mangdang.store/products/mp2
- https://github.com/mangdangroboticsclub/mini-pupper-4-sim
- https://discourse.openrobotics.org/t/mang-dang-creators-of-the-mini-pupper-joins-the-osra-a-mini-pupper-4-giveaway/60843

Rejected candidates: the address after each entry in that section is the page its deciding fact was read
from. Longer source lists for every candidate are in the numbered files beside this one.
