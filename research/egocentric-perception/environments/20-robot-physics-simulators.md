# Robot physics simulators for an egocentric legged-robot experiment: what exists, what runs here, and how real each can be made

Researched 2026-12-15. Every version number and date below was read from the project's own pages on that
day unless a line says "from memory, not checked".

## What the author should know from this angle

A general robot physics simulator does not model the real world by itself: it is an empty engine, and it is
only as real as the scene loaded into it, so every option below ranks below a real recording or a
scan-based simulator on the "models the real world" preference until a scan of a real room is loaded as the
scene. What these simulators add that a static scan cannot is things that move on their own and things that
respond to the agent (pushable bodies, hinged doors, other robots), plus a legged body with contact. On this
machine (12 GB video card, NVIDIA driver 580.178.04, no root) the one clean fit is MuJoCo used as a plain
Python library: it installs with pip, steps synchronously, documents its own determinism, casts lidar and
depth rays against the true triangles of a scanned mesh, and needs no video card for physics or rays. NVIDIA
Isaac Sim 6.2 is blocked twice by its own published requirements (it asks for driver 595.58.03 and a 16 GB
card; changing the driver needs root). Both vendor simulations are weaker than their marketing suggests: the
Mini Pupper package is a real walking simulation with a lidar, an IMU and a colour camera but no depth
camera, built on Gazebo Classic, which reached end of life in January 2025 and needs ROS 2 Humble installed
with apt; the Hiwonder ROSpider chapter documents arm planning and loading the model into Gazebo, and does
not document walking or any simulated sensor. Both robots' description files (URDF) can be fetched without
buying the robot, so either body can be imported into MuJoCo, but no simulator ships a ready walking
controller for either one, so the first experiments should use a kinematic "floating sensor" body or a
borrowed quadruped.

## Facts about this machine that decide several cases (read locally today)

- Video card: NVIDIA GeForce RTX 4070 SUPER, 12282 MiB, driver 580.178.04. (local command: nvidia-smi)
- glibc 2.39; gcc, g++, make, cmake, git and uv are present; pixi, micromamba, conda, docker, podman,
  apptainer, ROS and Gazebo are absent. (local commands: ldd --version, command -v)
- The NVIDIA EGL library (libEGL_nvidia.so.0) and its vendor file
  (/usr/share/glvnd/egl_vendor.d/10_nvidia.json) are installed, so off-screen rendering on the video card
  without a display should be possible; OSMesa (software rendering) and the NVIDIA OptiX library
  (libnvoptix.so.1) are also installed. No DISPLAY is set. Xvfb (a software-only virtual display) is
  installed. (local commands: ls /usr/lib/x86_64-linux-gnu, ls /usr/share/glvnd/egl_vendor.d)
- None of the simulators was installed or run for these notes. "Should work" below means the published
  requirements are met, not that it was tried.

## Summary table

"Steps from Python" means the experiment harness can call one function to advance one tick and get the
observation back in the same process. "Rootless" means it can be installed here without apt or sudo.

| Candidate | Latest release | Rootless here | Steps from Python | Lidar and depth | Verdict from this angle |
|---|---|---|---|---|---|
| MuJoCo (CPU library) | 4.1.0, 2026-12-01 | yes, pip | yes, in process | rays against true mesh triangles; depth by ray or by renderer | best fit |
| MuJoCo Warp and mjlab (video-card MuJoCo) | mjlab 1.6.1 | yes, pip | yes | ray-traced colour, depth, segmentation; ray-cast sensor | second step, when a learned gait is wanted |
| Isaac Sim 6.2 and Isaac Lab 3.0 | 6.2.0; 3.0.0, 2026-10-20 | pip, but driver and memory below requirement | yes | best sensor models of the set | blocked on this machine |
| Newton | 1.9.0, 2026-12-10 | yes, pip | yes | camera with depth; no lidar sensor documented | watch, do not adopt yet |
| Genesis World | 1.5.1, 2026-12-11 | yes, pip | yes | Lidar and DepthCamera ray sensors | credible alternative to MuJoCo |
| Gazebo Jetty | Sep 2025, supported to May 2031 | only through conda-forge packages (pixi) | partly; sensors arrive by message passing | gpu_lidar, depth and RGB-D cameras | poor fit |
| Webots | R2027a, 2026-12-03 | yes, tarball | yes, through a controller process | Lidar and RangeFinder rendered with OpenGL | workable fallback |
| CoppeliaSim | 4.11.0 | archive download | yes, remote stepping | vision and proximity sensors | licence excludes most non-university users |
| PyBullet | 3.2.7, 2025-01-30 | yes, pip on Python 3.10 | yes, in process | ray batch; software depth camera | works, but stagnant |
| Drake | 1.59.0, 2026-11-17 | yes, pip | yes, in process | RGB-D sensor; no lidar class | works, more to build |
| O3DE | 26.05, May 2026 | no (needs ROS 2 from apt) | no | lidar and camera through ROS 2 | reject |
| MangDang Mini Pupper vendor simulation | commits to 2026-05-30 | no as shipped | no | lidar, IMU, colour camera; no depth | take the URDF, not the simulation |
| Hiwonder ROSpider vendor simulation | undated documentation | no (vendor virtual machine) | no | none documented as simulated | take the URDF, not the simulation |

---

## 1. MuJoCo (the CPU library), with MuJoCo Menagerie

What it is. MuJoCo is an open-source rigid-body physics engine from Google DeepMind, used as a C library
with official Python bindings. MuJoCo Menagerie is DeepMind's collection of ready robot models for it.

Current state.
- Latest release is 4.1.0, dated December 1, 2026; before it 4.0.1 (November 11, 2026) and 4.0.0
  (November 6, 2026). Earlier in the autumn: 3.12.0 on August 20, 3.13.0 on September 8, 3.15.0 on
  October 5, 3.16.0 on October 14. At least seven releases in under four months; actively maintained.
  (https://mujoco.readthedocs.io/en/latest/changelog.html)
- Version 4.0.0 "Removed support for Python 3.10" and split the Python distribution into mujoco-core,
  mujoco-studio and mujoco. So on this machine it must run under Python 3.12.
  (https://mujoco.readthedocs.io/en/latest/changelog.html)
- Install is "pip install mujoco"; the mujoco-core package is described as "Minimal core simulation
  bindings depending only on numpy" and is suggested for headless servers.
  (https://mujoco.readthedocs.io/en/stable/python.html)
- Licence: Apache 2.0 (from memory, not re-checked today).

How it models the real world. Not at all by itself. It becomes real only by loading a mesh scanned from a
real place as the scene (see "Loading a scanned room" below).

Against the nine harness needs.
1. Sensors. A rangefinder sensor can be attached to a site (one ray) or to a camera, in which case "it
   outputs one distance measurement for each pixel in the camera image"; the optional depth field is "the
   distance of the hit point from the camera plane", matching a depth image. A one-row camera therefore
   gives a 2-D lidar scan and a full camera gives a depth image, with no rendering involved. Other sensors
   in the engine: accelerometer, gyro, velocimeter, magnetometer, jointpos, jointvel, framepos, framequat
   and more, which cover IMU, joint angles and odometry-like signals.
   (https://mujoco.readthedocs.io/en/stable/XMLreference.html)
   Colour images come from the renderer. MuJoCo "provides two rendering APIs: the classic rendering API
   (which uses OpenGL 1.5) and the filament rendering API" with physically based rendering; 3.13.0 added "a
   headless offscreen rendering sample". (https://mujoco.readthedocs.io/en/stable/python.html and
   https://mujoco.readthedocs.io/en/latest/changelog.html)
2. Actions. MuJoCo takes joint commands; a discrete alphabet (forward, turn, ...) has to be mapped either
   to a kinematic body that the harness moves directly, or to a gait controller. No gait controller is
   bundled with the core library. See "Gait" below.
3. Stepping. It is a library: one call advances one step in the calling process, no message passing.
   (https://mujoco.readthedocs.io/en/stable/python.html)
4. Reproducibility. The documentation states "MuJoCo's simulation pipeline is entirely deterministic and
   reproducible" and "Exact reproducibility is only guaranteed within a single version, on the same
   architecture." This matches a byte-identical replay gate if the MuJoCo version is pinned. Ray-based
   lidar and depth share that property; rendered colour images go through a graphics driver and were not
   checked for byte-identical repeatability.
   (https://mujoco.readthedocs.io/en/stable/computation/index.html)
5. Dynamic content. Anything expressible as bodies and joints: free boxes and balls that can be pushed,
   hinged doors, bodies moved on scripted paths, a second robot. A scanned room itself is static; the
   moving things are added by hand next to it. (general engine capability; from memory)
6. Ground truth. All state is in one data structure that the harness reads; nothing is published anywhere,
   so keeping it from the learner is a matter of what the harness passes on.
7. Tick cost. No single-thread figure for a quadruped was found today. A third-party 2026 paper reports
   about 1.2 million steps per second for a Unitree Go1 model in batched runs, which says nothing about one
   world on one core. This must be measured here. (https://arxiv.org/pdf/2605.24922)
8. Path to the robot. URDF files load directly (from memory). Menagerie has no Mini Pupper, no Hiwonder
   robot and no hexapod; its quadrupeds are Unitree A1, Go1 and Go2, ANYmal B and C, Google Barkour v0 and
   vB, and Boston Dynamics Spot, and it includes an Intel RealSense D435i camera model but no lidar model.
   (https://github.com/google-deepmind/mujoco_menagerie)
9. Licence. No gate.

Loading a scanned room.
- Mesh assets may be STL, OBJ or MSH files.
  (https://mujoco.readthedocs.io/en/stable/XMLreference.html)
- For contact, "collision detection works with the convex hull of the mesh", so a whole scanned room used
  as one mesh would behave as a solid lump for a body that walks into it. A walking body therefore needs
  the scan split into convex pieces, or a floor plane plus simple blocking shapes.
  (https://mujoco.readthedocs.io/en/stable/XMLreference.html)
- For rays this limit does not apply: the engine source intersects rays with the mesh's actual faces
  through a bounding volume hierarchy (function mj_rayMesh calling mju_rayTriangle), and a batch function
  mj_multiRay exists. So lidar and depth rays see the true scanned geometry even though contact does not.
  (https://raw.githubusercontent.com/google-deepmind/mujoco/main/src/engine/engine_ray.c)
- DISCOVERSE is an open-source (MIT) framework that pairs MuJoCo physics with 3-D Gaussian splat rendering
  of captured real scenes, with an optional lidar extra; its bundled robots are arms and one mobile
  manipulator, not quadrupeds, and it needs CUDA 11.8 or newer.
  (https://github.com/TATP-233/DISCOVERSE)

Gait: the open gap.
- MuJoCo Playground, DeepMind's environment suite, changed character in 2026. The current package
  ("playground>=1.1", Python 3.12 to 3.15) is "built by the MuJoCo team on top of reaf-sim, MuJoCo, and
  MuJoCo Warp" and its named robots are the SO-101 and YAM arms and a Unitree G1 humanoid tracking task; no
  quadruped joystick task is named. The older environments "remain available under rss2025, but are no
  longer uploaded to PyPI after playground==0.2.0". No pretrained policies are mentioned.
  (https://raw.githubusercontent.com/google-deepmind/mujoco_playground/main/README.md)
  From memory, not checked today: the older suite is where the Go1, Spot and Barkour joystick tasks lived.
- So a learned quadruped gait is a training job the author would run (see section 2), not a download.
- The cheapest honest route for a first experiment is a kinematic body: a sensor head the harness moves
  by a fixed amount per discrete action, with ray-based lidar and depth. That needs no gait and no video
  card. A walking Mini Pupper would need its open-loop gait code ported; the vendor's own repository now
  uses a "stanford_controller" package for this (section 11).

Runs on this machine. Yes by the published requirements: pip only, CPU only for physics and rays,
Python 3.12, EGL present for optional rendering. Not tried.

Main risks. No ready gait for either candidate robot; scan meshes need preparation for contact; the
project is moving fast across a major version (4.0 changed rendering defaults: 4.1.0 began to "interpret
material RGBA color values as linear colors instead of sRGB colors", a breaking change for rendered
images), so the version must be pinned. (https://mujoco.readthedocs.io/en/latest/changelog.html)

Confidence: high on versions, sensors, determinism statement and ray behaviour (all read today). Weakest
claim: that URDF import of the two vendor files works without hand repair (not tried).

---

## 2. MuJoCo Warp and mjlab (MuJoCo on the video card)

What they are. MuJoCo Warp is a version of MuJoCo that runs on NVIDIA video cards, maintained by Google
DeepMind and NVIDIA "as part of the Newton project". mjlab is a reinforcement-learning framework that puts
an Isaac-Lab-style task interface on top of MuJoCo Warp.
(https://github.com/google-deepmind/mujoco_warp and https://github.com/mujocolab/mjlab)

Current state.
- MuJoCo Warp was officially released with MuJoCo 3.5.0 (February 12, 2026), according to a search
  summary of that version's changelog; the changelog entry itself was not opened.
  (https://mujoco.readthedocs.io/en/3.5.0/_sources/changelog.rst.txt)
- Install is "pip install mujoco-warp"; Apache 2.0. No version number is shown on its repository page.
  "MuJoCo Warp requires an NVIDIA GPU for fast simulation but supports CPU for development and debugging."
  (https://raw.githubusercontent.com/google-deepmind/mujoco_warp/main/README.md)
- Its batch renderer ray-traces many cameras at once and lists "Mesh rendering", "Texture support",
  "Heightfield rendering", "Gaussian splat rendering" and "Fisheye camera projection and lens distortion,
  including fields of view of 180 degrees or more"; an optional OptiX backend exists.
  (https://raw.githubusercontent.com/google-deepmind/mujoco_warp/main/README.md)
- mjlab's newest numbered release in its documentation is v1.6.1. Requirements: "Training: Linux + NVIDIA
  GPU (Turing or newer) with driver 580+", Python 3.11 or higher; install with "uv add mjlab" or
  "pip install mjlab". Apache 2.0. The installed driver 580.178.04 meets this.
  (https://mujocolab.github.io/mjlab/main/source/installation.html)
- mjlab sensors: a camera sensor that "renders RGB and depth images on the GPU using MuJoCo Warp's
  ray-traced rendering pipeline" (depth as distance from the camera plane, plus segmentation), and a
  ray-cast sensor for "terrain scanning, obstacle detection, and depth sensing" with grid and pinhole
  patterns. No ready 360-degree single-ring lidar pattern is documented.
  (https://mujocolab.github.io/mjlab/main/source/sensors/rgbd_camera.html and
  https://mujocolab.github.io/mjlab/main/source/sensors/raycast_sensor.html)
- The repository page names a Unitree G1 velocity-tracking task; whether a Unitree Go1 quadruped task ships
  was not confirmed today. (https://github.com/mujocolab/mjlab)

How it models the real world. Not at all by itself; Gaussian splat rendering means a captured real scene
can supply the colour image, but a splat has no surface for contact or for lidar rays, so a mesh is still
needed beside it.

Fit. This is the route to a learned walking gait (train a velocity-tracking policy, then freeze it and
drive it with the discrete action alphabet). It is not needed for a kinematic-body first experiment.
Whether training fits in 12 GB was not found. Video-card physics is where byte-identical replay becomes
uncertain: no determinism statement was found for MuJoCo Warp itself; Isaac Lab's own page says MuJoCo
Warp on the video card is supported in its deterministic mode only with sensors disabled, while "CPU
MuJoCo ... is already reproducible".
(https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/reproducibility.html)

Confidence: medium. Weakest claim: reproducibility of a frozen policy run on the video card.

---

## 3. NVIDIA Isaac Sim and Isaac Lab

What they are. Isaac Sim is NVIDIA's robot simulator built on its Omniverse ray-tracing renderer and the
PhysX engine. Isaac Lab is the robot-learning framework on top of it.

Current state.
- Isaac Sim is at 6.2.0 (pip package 6.2.0.0); its release date is not shown on the release notes page.
  The requirements page was last updated October 14, 2026.
  (https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_python.html and
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- Isaac Lab's newest stable release is v3.0.0 (20 October; year 2026 inferred from context), targeting
  Isaac Sim 6.2, Python 3.12, PyTorch 2.11 with CUDA 13.0 and NVIDIA Warp 1.17.
  (https://github.com/isaac-sim/IsaacLab/releases)

Requirements against this machine.
- Minimum video card "GeForce RTX 4080", minimum video memory "16GB", minimum RAM 32 GB, operating system
  "Ubuntu 22.04/24.04". Required Linux driver "595.58.03". Notes: "GPUs with less than 16GB VRAM may be
  insufficient to run a complex scene rendering more than 16MP per frame" and "Due to VRAM constraints,
  some tutorials and benchmarks may not run on GPU below the minimum specifications."
  (https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- This machine has 12 GB and driver 580.178.04. The card is below the stated minimum, and the driver is
  older than the stated one; a driver change needs root, which is not available. Whether 6.2 refuses to
  start on driver 580 or only warns was not checked.
- The previous version 5.1.0 asked for Linux driver 580.65.06, which the installed driver satisfies, but
  it has the same 16 GB minimum and its documentation carries a banner that 5.1.0 is no longer supported.
  (https://docs.isaacsim.omniverse.nvidia.com/5.1.0/installation/requirements.html)
- Installation itself is rootless: "pip install isaacsim[all,extscache]==6.2.0.0" from
  https://pypi.nvidia.com, "Isaac Sim requires Python 3.12", "GLIBC 2.35+ ... is required", and the licence
  is accepted by setting OMNI_KIT_ACCEPT_EULA.
  (https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_python.html)

Sensors (the strongest of any candidate).
- Camera sensors, depth sensors and structured light cameras; ray-traced lidar, radar and acoustic sensors;
  physics-based IMU, contact, effort and joint-state sensors.
  (https://docs.isaacsim.omniverse.nvidia.com/latest/sensors/index.html)
- The ray-traced lidar is "simulated at render time on the GPU with RTX hardware", distinguishes rotary and
  solid-state units, and its returns depend on surface material; vendor configurations named are SICK
  picoScan, Ouster OS and HESAI XT32. The LDROBOT LD19 on the ROSpider is not named; custom units are
  authored as USD assets. (https://docs.isaacsim.omniverse.nvidia.com/latest/sensors/isaacsim_sensors_rtx_lidar.html)
- The structured light camera page describes projector patterns cycling on simulation time, but says its
  example "does not model a real depth-recovery rig", so it is not a calibrated model of a product such as
  the Orbbec Aurora930.
  (https://docs.isaacsim.omniverse.nvidia.com/latest/sensors/isaacsim_sensors_camera_structured_light.html)

How it models the real world. Photoreal synthetic by default. It can also render reconstructions of real
places: "NuRec (Neural Reconstruction) enables scene rendering in Omniverse using neural volumes derived
from real-world images"; four example scenes (Andoria, Wormhole, Cafe, Galileo) come from the Hugging Face
dataset nvidia/PhysicalAI-Robotics-NuRec. The page does not say the scenes carry collision meshes, and it
covers camera output, not lidar. The dataset licence was not checked.
(https://docs.isaacsim.omniverse.nvidia.com/6.2.0/assets/usd_assets_nurec.html)

Isaac Lab without Isaac Sim.
- "The standard installation runs without Isaac Sim; add Isaac Sim or other optional backends when your
  workflow needs them." and "Headless Newton simulation does not require RTX hardware."
  (https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html)
- In that mode the physics is Newton with the MuJoCo Warp solver, and the cameras are Newton's; it is then
  the same engine as section 2 or 4 with a heavier framework around it.
  (https://github.com/isaac-sim/IsaacLab/releases)

Reproducibility. For PhysX, "the simulation produces identical results for scenes with rigid bodies and
articulations" on the same hardware and version; results "can vary across different hardware
configurations". For rendering, a deterministic flag is needed "for reproducible imagery", and without
Warp's determinism mode "a tiled camera can render a few pixels differently from identical simulation
state". The page does not promise bit-identical output in general.
(https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/reproducibility.html)

Legged robots. From memory, not confirmed today (the environments page did not list them in the fetched
text): Isaac Lab ships velocity-tracking tasks for ANYmal, Unitree A1, Go1 and Go2, and Spot. The v3.0.0
notes mention "pretrained locomotion and manipulation policies" in browser demos.
(https://github.com/isaac-sim/IsaacLab/releases)

Verdict. The most realistic sensor models and renderer of the set, and blocked here by published
requirements that cannot be met without root (driver) and without a bigger card (memory). Licence: Isaac
Sim needs acceptance of NVIDIA's licence agreement (terms not read today); Isaac Lab's own licence was not
re-checked.

Confidence: high on the requirement numbers. Weakest claim: that 6.2 will not run at all on driver 580.

---

## 4. Newton

What it is. An open-source physics engine built on NVIDIA Warp, developed by NVIDIA, Google DeepMind and
Disney Research and managed by the Linux Foundation; it bundles several solvers, one of which is MuJoCo
Warp. (https://developer.nvidia.com/blog/newton-adds-contact-rich-manipulation-and-locomotion-capabilities-for-industrial-robotics)

Current state.
- Latest release v1.9.0 on 10 December 2026; v1.8.0 on 11 November; v1.7.0 on 14 October; v1.6.0 on
  10 September. A release a month, with migration notes in each. Version 1.0 was announced in March 2026.
  (https://github.com/newton-physics/newton/releases and
  https://dataconomy.com/2026/03/17/nvidia-launches-newton-1-0-physics-engine-for-industrial-robot-training/)
- Install "pip install newton" (extras: sim, importers, examples, and others); Python 3.11 minimum; NVIDIA
  card of the RTX 20 series or newer; "R580 or newer for CUDA 13"; no CUDA toolkit needed. The installed
  driver meets this. (https://newton-physics.github.io/newton/latest/guide/installation.html)
- Software licence: not stated on the pages read (documentation is CC-BY-4.0); Apache 2.0 from memory.

Sensors. SensorCamera gives "Ray-traced color, depth, surface normal, albedo, and shape-index images";
SensorIMU, SensorContact, SensorFrameTransform and an experimental SensorTactile also exist. No lidar
sensor or scan pattern is documented; a general ray function (newton.intersect_ray) exists.
(https://newton-physics.github.io/newton/latest/concepts/sensors.html and
https://github.com/newton-physics/newton/releases)

Importers. URDF, MJCF and USD appear in the release notes as import routes.
(https://github.com/newton-physics/newton/releases)

How it models the real world. Not at all by itself.

Reproducibility. Handled through Isaac Lab's wrapper: a deterministic mode with "gpu_to_gpu" and
"run_to_run" settings; "XPBD, and Featherstone are supported"; MuJoCo Warp on the video card only with
sensors disabled. (https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/reproducibility.html)

Verdict. Installable here and clearly the direction the NVIDIA and DeepMind tools are converging on, but
it changes monthly, has no lidar sensor, and its video-card determinism comes with restrictions. Nothing it
offers today beats plain MuJoCo for a one-robot, one-world, byte-identical experiment.

Confidence: medium. Weakest claim: the absence of a lidar sensor (read from one documentation page).

---

## 5. Genesis World

What it is. An open-source physics simulation platform for robotics from the company Genesis AI, written
in Python on its own compiler (Quadrants, a fork of Taichi), with its own renderer (Nyx).
(https://github.com/Genesis-Embodied-AI/genesis-world)

Current state.
- Latest release 1.5.1 on December 11, 2026; 1.5.0 on November 23; 1.4.7 on November 17; eight releases
  between September 23 and December 11. Version 1.0 was announced in May 2026. Very active.
  (https://pypi.org/project/genesis-world/ and
  https://www.marktechpost.com/2026/05/30/genesis-ai-releases-nyx-quadrants-and-genesis-world-1-0-physics-platform-for-scalable-robotics-foundation-model-evaluation/)
- "Requires Python>=3.12,<3.15"; install PyTorch first, then "pip install genesis-world"; source code under
  Apache 2.0. A CPU backend exists on every platform; NVIDIA cards use CUDA.
  (https://pypi.org/project/genesis-world/ and
  https://genesis-world.readthedocs.io/en/latest/user_guide/overview/installation.html)

Sensors.
- gs.sensors.Lidar returns ray-hit points and distances; gs.sensors.DepthCamera casts a pinhole ray grid
  and returns a depth image. Patterns: SphericalPattern (a Velodyne VLP-16 is given as
  "fov=(360.0, 30.0), n_points=(1800, 16)"), DepthCameraPattern, GridPattern, or a custom subclass. A
  single-ring 2-D lidar is not shown but the parameters look as if they allow it. Options include
  max_range, min_range and no_hit_value.
  (https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/raycaster.html)
- IMU with "linear acceleration, angular velocity, magnetic field"; noise, bias and drift apply "where the
  sensor models them, as the IMU does", and "delay and jitter always". Contact, tactile and other probes
  exist. Cameras render colour through a rasterizer, a ray tracer or a batch renderer.
  (https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/index.html)
- A named example, examples/sensors/lidar_teleop.py, drives a Unitree Go2 quadruped carrying a lidar or a
  depth camera. (https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/raycaster.html)

Robots and gait. URDF and MJCF import, plus OBJ, GLB and USD assets.
(https://github.com/Genesis-Embodied-AI/genesis-world)
A Go2 walking tutorial exists (go2_env.py, go2_train.py, go2_eval.py) that trains a policy with the rsl-rl
library; no pretrained policy download was found, and the tutorial calls its rewards simplified.
(https://genesis-world.readthedocs.io/en/latest/user_guide/policy_training/examples/locomotion.html)

How it models the real world. Not at all by itself. A mesh morph accepts .obj, .stl, .glb and .gltf files,
with convex decomposition through the CoACD library for contact, and the Nyx renderer has an example that
renders a 3-D Gaussian splat.
(https://genesis-world.readthedocs.io/en/latest/user_guide/assets/mesh_processing.html and
https://github.com/Genesis-Embodied-AI/genesis-world)

Runs on this machine. By the requirements, yes: pip, Python 3.12. The installation page's EGL advice
includes "sudo apt install -y libnvidia-gl-580", but the library that step provides is already present
here (libEGL_nvidia.so.0 and the 10_nvidia.json vendor file), so the step should not be needed.
(https://genesis-world.readthedocs.io/en/latest/user_guide/overview/installation.html)

Main risks. No determinism statement was found; a release every one to three weeks means results depend
on an exact pinned version; video memory need was not found.

Confidence: medium. Weakest claim: reproducibility, which is undocumented as far as was found.

---

## 6. Gazebo (Harmonic, Ionic, Jetty)

What it is. The open-source robot simulator from Open Robotics, a separate application built from a set of
libraries, normally used together with ROS 2.

Current state.
- Jetty: released September 2025, long-term support to May 2031, the current release. Harmonic: September
  2023, long-term support to May 2029. Ionic: September 2024, end of life December 2026. A rolling
  development stream called Rotary exists, and the next named release is planned for March 2027.
  (https://gazebosim.org/docs/all/releases)
- "Binary installation is the recommended method of installing Gazebo", which on Ubuntu means apt and so
  root. (https://gazebosim.org/docs/latest/install/)

Rootless route. conda-forge packages exist for Jetty, Harmonic and Ionic. The announcement gives
"pixi init ." then "pixi add gz-jetty" then "pixi shell" (posted October 18, 2025).
(https://discourse.openrobotics.org/t/gazebo-jetty-conda-forge-packages-are-available/50596)
pixi itself "is a single executable and can be run without any external dependencies" and its installer
moves the binary to ~/.pixi/bin, so no root is needed, but it is a package manager this machine does not
have yet. (https://pixi.prefix.dev/latest/installation/)
Not tested here; rendering on the video card from a conda environment was not checked.

Against the harness needs.
- Sensors: IMU, contact, and "gpu_lidar", the last needing the sensors system with the ogre2 render
  engine; depth and RGB-D cameras exist as sensor types (the camera types from memory).
  (https://gazebosim.org/docs/latest/sensors/)
- Headless rendering on the video card exists through EGL with the --headless-rendering option, ogre2
  only. (https://gazebosim.org/api/sim/9/headless_rendering.html)
- Stepping from Python: "Gazebo provides a Python API to interact with the world", limited for now to a
  TestFixture class, run with server.run(True, 1000, False). The page documents no sensor access; sensor
  data is published on Gazebo Transport topics and read by a subscriber, that is, by message passing.
  (https://gazebosim.org/api/sim/10/python_interfaces.html and https://gazebosim.org/docs/latest/sensors/)
- Reproducibility: no determinism statement found. Sensor messages arriving asynchronously make a
  byte-identical gate hard to guarantee.
- Walking robot: in practice driven through ROS 2 control packages; the ROS-to-Gazebo bridge is available
  on the RoboStack conda channel (ros-humble-ros-gz), which is also rootless but adds a whole ROS
  installation. (https://anaconda.org/robostack-humble/ros-humble-ros-gz)

How it models the real world. Not at all by itself; scenes are hand-built worlds. Meshes can be loaded.

Verdict. Poor fit: a separate application, sensors by message passing, root for the normal install, and
neither vendor simulation targets it (Mini Pupper targets the retired Gazebo Classic, section 11).

Confidence: medium. Weakest claim: that sensor images cannot be read synchronously from Python (inferred
from the documentation's silence and a forum answer, not from the source).

---

## 7. Webots

What it is. An open-source desktop robot simulator from Cyberbotics, with its own scene format, a robot
library and controller programs in Python, C or C++.

Current state.
- Latest official release R2027a on 3 December 2026, with nightly builds daily; Linux assets are a .deb,
  a tar.bz2 archive and a snap, for Ubuntu 22.04, 24.04 and 26.04.
  (https://github.com/cyberbotics/webots/releases)
- "The tarball package can be installed without the root privileges"; the apt and .deb routes need root.
  (https://raw.githubusercontent.com/cyberbotics/webots/master/docs/guide/installation-procedure.md)
- Licence: Apache 2.0 (from memory, not checked today).

Against the harness needs.
- Sensors: the Lidar node has fields for horizontal resolution, field of view, number of layers, range and
  Gaussian noise, and a "rotating" type; it "measures depth information (in meters) from an OpenGL
  rendering" and copies range images from video memory each step. So lidar and depth need rendering.
  (https://raw.githubusercontent.com/cyberbotics/webots/master/docs/reference/lidar.md)
- Stepping: the learner would be an external controller process that Webots waits for when the robot's
  synchronization field is on; it is an application plus a controller, not a library.
  (https://raw.githubusercontent.com/cyberbotics/webots/master/docs/guide/running-extern-robot-controllers.md)
- Headless: options --batch, --no-rendering, --minimize, --stdout exist; the page does not say whether a
  display is needed or whether cameras work with rendering off. Xvfb is installed here, but that would
  give software rendering. Not resolved.
  (https://raw.githubusercontent.com/cyberbotics/webots/master/docs/guide/starting-webots.md)
- Robots: from memory, not confirmed today (the robot list page could not be fetched): the library
  includes Boston Dynamics Spot and a hexapod (Mantis). No Mini Pupper or Hiwonder model is known.
- Reproducibility: not checked.

How it models the real world. Not at all by itself; bundled worlds are hand-built.

Verdict. A workable fallback with an unusually complete robot library, but it is an application with a
rendering dependency for every range sensor, and its headless behaviour on this machine is unresolved.

Confidence: medium-low. Weakest claim: headless rendering on the video card without a display.

---

## 8. CoppeliaSim

What it is. A commercial robot simulator (formerly V-REP) from Coppelia Robotics with free educational
use, scripting in Python and Lua, and a choice of physics engines.

Current state.
- Version 4.11.0 rev0; release date not shown. Linux builds for Ubuntu 24.04 and 26.04. Physics engines
  named: MuJoCo, Bullet, ODE, Newton and Vortex. Vision sensors and volumetric proximity sensors.
  (https://www.coppeliarobotics.com/)
- Licence: "CoppeliaSim Edu is exclusively available for use by students, teachers and professors of
  schools and universities" and "cannot be used by companies, research institutions, non-profit
  organisations, foundations". Other users need the Lite or Pro edition; Pro is "Contact us for pricing"
  and no Lite price is shown. (https://www.coppeliarobotics.com/downloads)
- Python control is through a ZeroMQ remote interface with a stepping mode that is "synchronized with each
  simulation step"; install "python3 -m pip install coppeliasim-zmqremoteapi-client". The page notes this
  first version of the Python interface is deprecated in favour of a second one.
  (https://manual.coppeliarobotics.com/en/zmqRemoteApiOverview.htm)

How it models the real world. Not at all by itself.

Verdict. Reject unless the author is a student or teacher at a school or university: the free edition's
terms exclude everyone else, and nothing here is unavailable in an open-source candidate.

Confidence: high on the licence wording. Weakest claim: none of the technical behaviour was checked.

---

## 9. PyBullet

What it is. The Python binding of the Bullet physics engine, used in process as a library.

Current state.
- Latest version 3.2.7, released January 30, 2025; the one before was 3.2.6 on November 28, 2023. Linux
  wheels exist for CPython 3.6 through 3.11; for Python 3.12 only the source distribution is available.
  Licence zlib. (https://pypi.org/project/pybullet/)
- The repository README says "The Issue tracker was flooded with support questions and is closed until it
  is cleaned up." (https://github.com/bulletphysics/bullet3)
- On this machine: the Python 3.10 wheel applies, or a source build under 3.12 (a compiler is present).

Against the harness needs (all from memory, not checked today). Loads URDF; steps with one call in
process; deterministic on one machine; a batch ray test gives lidar; a built-in software camera gives
colour, depth and segmentation without a video card; static triangle meshes can be used for collision.
Quadruped examples exist (Laikago, Minitaur, Unitree A1).

How it models the real world. Not at all by itself.

Verdict. Meets the stepping and reproducibility needs and runs anywhere, but development has nearly
stopped (two releases in three years) and it offers nothing MuJoCo lacks.

Confidence: high on release facts; low on the capability list (memory only).

---

## 10. Drake

What it is. A C++ and Python toolbox for modelling and control of robots from the Toyota Research
Institute and MIT, with a rigid-body simulator and a camera simulation.

Current state.
- Latest release v1.59.0 on 17 November 2026; v1.58.0 on 15 October; v1.57.0 on 10 September. Monthly
  releases. (https://github.com/RobotLocomotion/drake/releases)
- Ubuntu 24.04 with Python 3.12 is supported through pip, a binary archive and apt.
  (https://drake.mit.edu/installation.html)
- Licence: BSD 3-clause (from memory, not checked today).

Against the harness needs.
- Sensors: RgbdSensor is "A meta-sensor that houses RGB, depth, and label cameras"; Accelerometer and
  Gyroscope are ideal sensors; there is no lidar class (a one-row depth camera would stand in).
  (https://drake.mit.edu/doxygen_cxx/group__sensor__systems.html)
- Stepping: an in-process library. Reproducibility: deterministic by design (from memory, not checked).
- Robots: reads URDF, SDF and MJCF (from memory). No stock legged gait controller.

How it models the real world. Not at all by itself.

Verdict. Sound and installable, but more has to be built (lidar, gait, scene handling) than with MuJoCo.

Confidence: medium. Weakest claim: determinism and importers, from memory.

---

## 11. O3DE (Open 3D Engine)

What it is. An open-source game engine under the Linux Foundation with robotics add-ons.

Current state.
- Latest release 26.05 (late May 2026); documentation lists a 26.10 development version.
  (https://phoronix.com/news/o3de-26.04-released and https://docs.o3de.org/docs/welcome-guide/requirements/)
- Its robotics add-ons support ROS 2 Humble, Jazzy, Kilted and Lyrical, assume "the desktop version of
  ROS 2 is installed", and ask for several ros packages through "sudo apt install".
  (https://docs.o3de.org/docs/user-guide/interactivity/robotics/project-configuration/)

Verdict. Reject: it needs ROS 2 installed with root, it is driven through ROS 2 rather than stepped from
Python, and its hardware needs were not found.

Confidence: medium. Weakest claim: that no Python stepping route exists (not found, not proven absent).

---

## 12. Vendor simulation: MangDang Mini Pupper (repository mini_pupper_ros, branch ros2-dev)

What it models, read from the vendor's files.
- The branch contains fifteen packages including mini_pupper_description, mini_pupper_simulation,
  mini_pupper_slam, mini_pupper_navigation and stanford_controller. Licence Apache 2.0, "Copyright
  2022-2026 MangDang". The README states "Ubuntu 22.04 with ROS 2 Humble".
  (https://github.com/mangdangroboticsclub/mini_pupper_ros/tree/ros2-dev)
- Recent commits: May 30, 2026 (notices), May 29, 2026 ("Fix Gazebo yaml parsing problem"), May 10, 2026
  ("Feature/remove champ"), May 7, 2026 ("Feature/integrate ros2 control"), November 8, 2025 ("added
  camera to URDF of robot, enabling camera usage in Gazebo"). So it is maintained, and the earlier CHAMP
  gait controller has been removed.
  (https://github.com/mangdangroboticsclub/mini_pupper_ros/commits/ros2-dev)
- The simulation package depends on gazebo_ros, gazebo_ros_pkgs, gazebo_plugins and gazebo_ros2_control.
  These are Gazebo Classic packages, not the current Gazebo.
  (https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_simulation/package.xml)
- Gazebo Classic reached end of life at the end of January 2025: no more fixes or updated binaries.
  (https://discourse.openrobotics.org/t/gazebo-classic-11-has-reached-end-of-life/48458)

Does it simulate walking? Yes. The launch file starts Gazebo, spawns the robot, starts ros2_control
controllers, then the Stanford controller, then a converter from /cmd_vel velocity commands to robot
commands; the documentation drives it with teleop_twist_keyboard. It also documents mapping
(mini_pupper_slam) and navigation (mini_pupper_navigation, Nav2) in simulation.
(https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_simulation/launch/bringup.launch.py
and https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/docs/detailed-setup-guide.md)

Which sensors does it simulate? Read from the robot description file:
- A 2-D lidar: sensor type "ray", 1040 samples over 0 to 6.28 radians, 30 Hz, range 0.2 to 50.0 m,
  Gaussian noise with standard deviation 0.004, published on /scan.
- An IMU at 50 Hz on /imu/data, with no noise defined.
- A colour camera, 640 by 480, 30 Hz, horizontal field of view 1.396 radians, on /image_raw.
- No depth camera.
- A ground-truth pose plugin (libgazebo_ros_p3d.so) publishing the base pose in the odom frame at 10 Hz.
  So the "odometry" in this simulation is the true pose with small noise added; a learner fed this
  simulation's odometry would be receiving ground truth.
(https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_description/urdf/mini_pupper_2/mini_pupper_description.urdf.xacro)

The world. Two world files, empty.world and mini_pupper_home.world (the default). They were not opened;
by name the second is a hand-built house, not a scan.
(https://github.com/mangdangroboticsclub/mini_pupper_ros/tree/ros2-dev/mini_pupper_simulation/worlds)

Is the URDF available without buying the robot? Yes: the description package is in the public repository
under Apache 2.0. It defines 12 revolute joints (three per leg) and refers to STL meshes. It is a xacro
file, so it must be expanded to plain URDF before another simulator can read it.
(https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_description/urdf/mini_pupper_2/mini_pupper_description.urdf.xacro)

Can it run on this machine? Not as shipped. The setup guide says "Ubuntu 22.04 + ROS 2 Humble is
required", and the installer script runs sudo apt several times.
(https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/docs/detailed-setup-guide.md
and https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/pc_install.sh)
A rootless attempt through the RoboStack conda channel is conceivable but was not investigated beyond
noting that the channel exists and has an open report that the Gazebo Classic and new Gazebo bridges
cannot be installed together. (https://anaconda.org/robostack-humble/ros-humble-ros-gz)

Verdict. A genuine walking simulation with three of the four sensors of interest, on a retired simulator,
inside ROS, on wall-clock message passing. Worth taking from it: the URDF and the Stanford gait code. Not
worth adopting as the experiment environment.

Confidence: high (read from the files). Weakest claim: the nature of the home world, judged by its name.

---

## 13. Vendor simulation: Hiwonder ROSpider (documentation chapter "MoveIt and Gazebo Simulation")

Source for everything in this section unless another is given:
https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/10_Movelt_%26_Gazebo_Simulation.html
(the whole page, about 169000 characters, was read in two parts).

What the chapter contains.
- 10.1 installing VMware and importing a vendor virtual machine image; 10.2 importing a "Feature Package";
  10.3 an introduction to URDF; 10.4 MoveIt2 simulation; 10.5 Gazebo simulation.
- "This section is based on configuration and simulation within a virtual machine." The commands use
  ros-humble packages and colcon, so the image is ROS 2 Humble; the Ubuntu and Gazebo versions are not
  stated.

Does it simulate walking? Not as documented. Section 10.4 plans motion for the robotic arm only (the one
planning group named is "arm"). Section 10.5 has two parts, an introduction to Gazebo and "Gazebo Xacro
Model Visualization", with one command, "ros2 launch robot_gazebo worlds.launch.py", followed by a tour of
the Gazebo window tools (select, move, rotate). Nothing about a gait, velocity commands or keyboard
control appears.

Does it simulate the lidar, the depth camera and the IMU? The robot description is assembled from files
named materials, inertial_matrix, base, lidar, imu, depth_camera, arm and gripper, so those devices exist
as parts of the model. The chapter shows no sensor plugin, no sensor topic and no sensor output, so
whether the Gazebo model produces lidar, depth or IMU data is not established by the documentation. No
leg files are listed in that table and the text does not describe the 18 leg joints; whether the legs are
articulated in the description was not confirmed.

Is the URDF available without buying the robot? Apparently yes. The chapter links three public Google
Drive folders: the virtual machine software, the virtual machine image, and the Feature Package. The
Feature Package folder was viewable without signing in and lists simulations.zip (33.8 MB) and a small
.typerc file; the chapter says the description lives at ros2_ws/src/simulations/rospider_description/urdf
with rospider.xacro as the main file. The archive was not downloaded, so its contents and its licence are
unverified. (https://drive.google.com/drive/folders/14vpqxGBRmrJOEMnqXS1iwp8ipDndMqwE?usp=sharing)
One mesh path in the chapter refers to a "jetspider_description" package, which suggests the files were
adapted from an earlier product.

Public source code. Hiwonder's GitHub organization shows no ROSpider repository among the ten of its 46
repositories that were visible; a "MiniHexa" repository exists. (https://github.com/Hiwonder)

Verdict. There is no vendor walking simulation to adopt. The usable artefact is the description package,
if the archive holds what the chapter says. A hexapod gait for simulation would have to be written or
ported from the robot's own code; a search summary of the vendor's motion-control chapter mentions a
tripod gait script on the robot at ros2_ws/src/example/example/body_control/include/tripod_gait.py.
(https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/2_Motion_Control_Course.html)

Confidence: medium-high on what the chapter documents; low on what the archive contains.

---

## 14. Which of these can load a real scanned room or house as the scene

A scan arrives either as a triangle mesh (from datasets of scanned buildings, or from a phone or lidar
scan of the author's own room) or as a Gaussian splat reconstruction. A mesh serves rays and, after
preparation, contact. A splat serves the colour image only.

- MuJoCo: yes for meshes (STL, OBJ, MSH). Rays hit the true triangles; contact uses the convex hull, so
  contact needs the mesh cut into convex parts. MuJoCo Warp's renderer lists Gaussian splat rendering.
  (https://mujoco.readthedocs.io/en/stable/XMLreference.html ,
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/src/engine/engine_ray.c ,
  https://raw.githubusercontent.com/google-deepmind/mujoco_warp/main/README.md)
- Genesis World: yes for meshes (.obj, .stl, .glb, .gltf) with built-in convex decomposition; its Nyx
  renderer has a Gaussian splat example.
  (https://genesis-world.readthedocs.io/en/latest/user_guide/assets/mesh_processing.html)
- Isaac Sim: yes, and the most developed route for splats (NuRec scenes as USD stages rendered with
  polygon content); collision for a splat scene must be supplied separately as a mesh.
  (https://docs.isaacsim.omniverse.nvidia.com/6.2.0/assets/usd_assets_nurec.html and
  https://developer.nvidia.com/blog/how-to-instantly-render-real-world-scenes-in-interactive-simulation)
- Newton: meshes through its importers and USD; splats not mentioned on the sensor page.
  (https://newton-physics.github.io/newton/latest/concepts/sensors.html)
- Gazebo, Webots, CoppeliaSim, PyBullet, Drake: each loads triangle meshes as static scene geometry (from
  memory, formats and limits not checked today).
- In every case the scan is static. Things that move on their own or respond to the agent have to be
  added as separate bodies placed inside the scanned room.
- Which scan datasets exist and what their licences are is outside these notes.

## Not checked

- Nothing was installed or run. Every "runs on this machine" statement compares published requirements
  with the machine; none is a test.
- The cost of one tick for any candidate on this machine. No single-world, single-core figure was found.
- Whether Isaac Sim 6.2 refuses to start on driver 580.178.04 or only warns, and how it behaves on 12 GB.
- Whether mjlab or Genesis locomotion training fits in 12 GB of video memory.
- Whether rendered colour images (MuJoCo classic or Filament renderer through EGL, Genesis, Newton) are
  byte-identical run to run on this machine. Only MuJoCo's physics determinism statement was read.
- Any determinism statement for Genesis World, MuJoCo Warp by itself, Gazebo, Webots, CoppeliaSim,
  PyBullet or Drake.
- Whether MuJoCo applies the noise attribute of its sensors or leaves noise to the user.
- Licences taken from memory: MuJoCo (Apache 2.0), Newton software (Apache 2.0), Webots (Apache 2.0),
  Drake (BSD 3-clause). NVIDIA's Isaac Sim licence terms and the NuRec dataset licence were not read.
- The contents of the Hiwonder simulations.zip archive: whether it has all 18 leg joints, sensor plugins,
  a Gazebo world, and under what licence. The Gazebo version in the Hiwonder virtual machine.
- The contents of mini_pupper_home.world, and whether the Mini Pupper xacro file expands and imports into
  MuJoCo without hand repair.
- Whether the simulated Mini Pupper lidar (1040 samples, 50 m, 30 Hz) matches the real unit sold with the
  robot, and the real specifications of the ROSpider's LD19 lidar and Aurora930 depth camera.
- Whether the Gazebo conda-forge packages render on the video card from a pixi environment, and whether
  RoboStack still carries Gazebo Classic packages for ROS 2 Humble.
- Webots: whether a display is required, whether cameras and lidars work with rendering disabled, its
  robot list (Spot, Mantis hexapod), and its reproducibility.
- Isaac Lab 3.0's list of legged tasks and pretrained policies; mjlab's list of bundled robots beyond the
  Unitree G1; the contents of the rss2025 folder in MuJoCo Playground.
- PyBullet and Drake capability lists beyond what is cited (ray batch, concave static meshes, importers).
- O3DE hardware requirements and whether 26.10 has been released.
- Release dates for Isaac Sim 6.2.0 and CoppeliaSim 4.11.0; the year of the Isaac Lab v3.0.0 release date
  is inferred.
