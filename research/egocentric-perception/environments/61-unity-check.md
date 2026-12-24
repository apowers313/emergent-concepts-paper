# Unity as the 3-D simulation environment: fact check (2026-12-19)

Scope: how well the Unity game engine, and the research simulators and toolkits built on it,
would serve a small research project that needs a first-person sensor stream, stepped from
Python, on one Ubuntu 24.04 machine with an RTX 4070 SUPER and no root access.

Method: web research only on 2026-12-19. Nothing was installed or run. Every claim carries the
URL it was read from. "(search summary)" means only a search-result snippet was seen, not the
page. "Not verified" means no page confirming it was read. This document reports facts and does
not recommend for or against.

Reading note on licensing: the license paragraphs quote Unity's pages; they are not legal advice.

---

## 1. Short answers

| Need | Short answer |
|---|---|
| 1. First-person color, depth, lidar, self-motion | Color: yes. Metric depth: yes in AI2-THOR (float32 meters); in a custom Unity project it is a shader you write. Lidar: third-party package (UnitySensors, 3-D models only) or Unity's own sensors, which now sit behind an Industry license. |
| 2. Small discrete action set stepped from Python | Yes. AI2-THOR `controller.step(action=...)`; ML-Agents `env.step()` over a local socket. No current per-step cost figure was found. |
| 3. Exact repeatability | Unity's own manual hedges for PhysX ("true determinism with PhysX has other challenges"). The DOTS Unity Physics package is documented as deterministic. No Unity statement on bit-identical rendered images was found. |
| 4. Rich indoor and outdoor worlds | Indoor: AI2-THOR and ProcTHOR houses are ready-made but synthetic, not scans. Outdoor: must be assembled in the editor from demo scenes and Asset Store packs; the Asset Store terms prohibit using assets to train or as inputs to machine-learning models without consent. Gaussian splats: a maintained-by-one-person MIT plugin renders them; no collision. |
| 5. Things that move or respond when pushed | AI2-THOR: openable, pickupable, moveable objects with physics. People and animals: not found ready-made in the research simulators. |
| 6. Ground truth separable from observations | Yes in AI2-THOR (metadata is a separate field of each event). Unity's Perception package is discontinued. |
| 7. Tens of thousands of ticks, headless | AI2-THOR has a true display-less mode (Vulkan). A plain Unity player needs an X display to render; ML-Agents documents xvfb. |
| 8. Path to a small legged robot | URDF Importer exists but was last pushed 2023-10-02. A Unity legged-robot training platform exists (Unitree Go2). No hexapod model for Unity was found. |
| 9. License for academic research | The engine is the weak point: Unity Personal is stated as "for gaming and entertainment applications only". Prebuilt simulators are Apache-2.0 or BSD-2-Clause. |
| Runs on this machine | Partly. See section 12. |

---

## 2. Unity itself

### Versions and dates

- Unity 6.7 LTS was announced on 2026-12-09, with "two years of regular bug-fix patches and
  critical platform updates". https://unity.com/blog/unity-6.7-lts-is-now-available
- The current manual documents "Unity 6.7 (6000.7)". Its version switcher marks 6000.7, 6000.3
  and 6000.0 as LTS, 7000.0 as Beta, and 6000.1, 6000.2, 6000.4, 6000.5, 6000.6 as unsupported.
  https://docs.unity.com/en-us/engine/current/manual
- Unity 6.3 LTS was released 2025-12-04 and is supported until December 2027; Unity 6.0 LTS
  support ran through October 2026. https://unity.com/releases/unity-6/support (dates for 6.3
  release: search summary of https://unity.com/blog/unity-6-3-lts-is-now-available)
- Unity 6.6 (6000.6.0f1) was released 2026-08-31 as a "Supported" (non-LTS) release (search
  summary of https://discussions.unity.com/t/unity-6-6-is-now-available/1735357).
- Unity 7 is "arriving in early 2027" and "introduces a modernized engine core based on CoreCLR".
  https://unity.com/blog/unity-6.7-lts-is-now-available
- Exact build number of the 6.7 release (6000.7.0f1): not verified.

Consequence for a new project: there is an engine-core change (Mono to CoreCLR) scheduled within
months. Unity says projects on 6.7 LTS "will not be facing a breaking leap".
https://unity.com/blog/unity-6.7-lts-is-now-available

### Licensing of the engine for research

- Unity Personal: free, "For gaming and entertainment applications only", for revenue or funding
  under $200K USD in the prior 12 months. https://unity.com/products
- Unity Pro: $210/month or from $2,310/year. https://unity.com/products
- "Unity Industry plan is required if you create applications outside of games or entertainment"
  when total finances exceed $1,000,000 USD; "Industry customers may not use Unity Personal";
  Industry customers may use Pro or Enterprise only if total finances do not exceed $1,000,000.
  https://unity.com/products
- Editor terms (last updated 2026-11-16): "Industry Customer" covers anyone licensing Unity "for
  any use that is not solely for games or entertainment purposes". For government, non-profit,
  educational or academic institutions, Total Finances means "your budget for the entire entity or
  institution". "If your Total Finances exceed $200,000 USD you may not use Unity Personal at all,
  even for internal projects or prototyping." https://unity.com/legal/editor-terms-of-service/software
- Unity Student plan: free for "Students enrolled in an accredited educational institution"; the
  Student Plan financial threshold is $1,000,000 USD; eligibility is limited to ten cumulative
  years. https://unity.com/products and https://unity.com/legal/editor-terms-of-service/software
- Education Grant License: for accredited academic institutions whose primary purpose is teaching;
  individuals are not eligible; institutions "building projects for research, industry, or
  commercial use" are directed to a discounted Unity Pro license.
  https://unity.com/products/unity-education-grant-license
- The editor terms do not mention machine learning as a restricted use.
  https://unity.com/legal/editor-terms-of-service/software

Plain reading of those pages: a research simulation is a use that is "not solely for games or
entertainment", so the free Personal plan is not clearly available for it; the applicable paid
plan depends on the size of the entity (an individual, or a whole institution's budget). Which
plan applies to this project is not verified and would need Unity's answer.

This applies to the Unity Editor. Prebuilt research simulators (AI2-THOR, ThreeDWorld) ship a
built player under their own open licenses (section 5); whether running such a prebuilt player
requires any Unity plan is not verified.

### Linux editor and Linux player support

- Unity 6.3 system requirements list Ubuntu 22.04 and 24.04 for the Editor and for the desktop
  player; graphics "OpenGL 3.2+ or Vulkan-capable"; GPUs "Nvidia and AMD"; "Nvidia official
  proprietary driver"; desktop environment "GNOME on X11 or Wayland". On Ubuntu 24.04, Wayland is
  supported with Nvidia proprietary drivers 550 and above.
  https://docs.unity.com/en-us/engine/6000.3/manual/get-started/install-and-upgrade/getting-started-installing-unity/system-requirements
- Dedicated Server target on Linux: "No explicit GPU support". Same URL.
- Unity Hub on Linux: the .deb and .rpm routes use sudo. An AppImage and a Flatpak bundle are also
  published: "Both work on most Linux distributions and don't need root access." If the AppImage
  fails on FUSE, `--appimage-extract-and-run` is the documented fallback.
  https://docs.unity.com/en-us/hub/install-hub-linux
- Unity Personal is activated by signing in to the Unity Hub; the offline activation method "isn't
  available for... Unity Personal". https://docs.unity.com/en-us/hub/manage-license
- The Hub command line is deprecated: "Unity Hub 4.0 and later don't run Hub CLI commands. Use the
  Unity CLI instead." https://docs.unity.com/en-us/hub/cli-overview
- Where the Hub installs editors on Linux, and whether the editor's shared-library dependencies
  are already satisfied on a stock Ubuntu 24.04 without apt: not verified (the Hub pages read did
  not state it). https://docs.unity.com/en-us/hub/add-editor

### Headless modes

- Editor `-batchmode`: runs "without the need for human interaction". `-nographics`: "Unity
  doesn't initialize the graphics device".
  https://docs.unity.com/en-us/engine/6000.3/manual/unity-editor/command-line-arguments/editor
- Player "desktop headless mode": "allows you to run applications in batchmode on any desktop
  platform without initializing the graphics device", by passing `-batchmode` and `-nographics`.
  No graphics device means no camera images.
  https://docs.unity.com/en-us/engine/current/manual/platform-specific/dedicated-server/desktop-headless-mode
- Unity 6.7 "Headless Editor" (Linux x86_64, for containers): "renders nothing: it uses a null
  graphics device"; "Named user licenses, including Unity Personal, and serial-based activation
  aren't supported in a container"; "Floating license servers aren't available for Unity Personal."
  https://docs.unity.com/en-us/engine/6000.7/manual/building-and-publishing/docker/introduction
- A standard Linux player run with -batchmode still creates a window and needs an X server
  (search summary of https://forum.unity.com/threads/linux-headless-binary-does-not-work.705197/).
- The old "Linux Headless Simulation" build (Vulkan rendering with no display) belonged to Unity
  Simulation, which "is deprecated as of December 2023, and is no longer available" (search summary
  of https://docs.unity3d.com/Simulation/manual/build/lhs-build.html).
- A "Headless Linux build target" has returned inside Simulation Pro (section 4), which requires a
  Unity Industry license. https://unity.com/blog/unity-simulation-pro-early-access

---

## 3. ML-Agents (Unity's Python bridge and training toolkit)

### State and maintenance

- Unity package `com.unity.ml-agents` 4.1.0 is dated 2026-07-27 (migrated the Python side "from gym
  to gymnasium"); 4.0.3 is 2026-04-17; 4.0.2 is 2026-02-03; 4.0.1 is 2025-12-04; 4.0.0 is
  2025-08-28 and raised the minimum Unity version to 6000.0.
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.1/changelog/CHANGELOG.html
- Latest commits on the default branch are 2026-10-27 and 2026-10-29 (one is "Adding CoreCLR").
  https://api.github.com/repos/Unity-Technologies/ml-agents/commits?per_page=5
- Repository: not archived, last push 2026-12-14, about 20.0k stars, 29 open issues and pull
  requests combined. https://api.github.com/repos/Unity-Technologies/ml-agents
- License: Apache-2.0. https://github.com/Unity-Technologies/ml-agents
- Latest tagged GitHub release is release_23 (package 4.0.0).
  https://github.com/Unity-Technologies/ml-agents/releases
- The Python packages on PyPI lag: `mlagents-envs` 1.1.0 was uploaded 2024-10-05, requires Python
  `<=3.10.12,>=3.10.1`, and pins `numpy <1.24.0,>=1.23.5`, `protobuf <3.21`, `grpcio <=1.48.2`,
  `pettingzoo ==1.15.0`. https://pypi.org/pypi/mlagents-envs/json
- The 4.1 install page still says Python 3.10.12, created with Conda or Mamba, then
  `python -m pip install mlagents==1.1.0`; it does not mention uv.
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.1/manual/Installation.html

Fit to the machine: Python 3.10 is inside the supported range only up to 3.10.12; Python 3.11 and
3.12 are outside the PyPI package's declared range. Whether uv can supply 3.10.12 and resolve the
pins without Conda: not verified.

### The Python bridge and one step

- `env.reset()` and `env.step()` advance the simulation "until an Agent" needs input; a Python step
  does not correspond to one Unity `Update` or `FixedUpdate`. Communication runs "over an open
  socket without authentication"; `worker_id` selects the port. A built player is launched with
  `UnityEnvironment(file_name="...", seed=1, side_channels=[])`.
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Python-LLAPI.html
- The transport is gRPC (the Python package depends on grpcio). https://pypi.org/pypi/mlagents-envs/json
- Discrete actions are an integer array with action masking.
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Learning-Environment-Design-Agents.html
- Stepping can be made manual: `Academy.Instance.DisableAutomaticStepping()` then
  `Academy.Instance.EnvironmentStep()`. Physics speed-up is capped: "can only be increased to 100x
  real-time". https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Package-Limitations.html
- Side channels carry extra data between Python and Unity and only exchange messages when
  `env.step` or `env.reset()` is called.
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Python-LLAPI.html
- Cost of one step with a camera observation: no published figure was found. The docs say only
  that visual observations are "typically less efficient and slower to train".
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Learning-Environment-Design-Agents.html

### Sensors in ML-Agents

- Visual observations come from `CameraSensor` or `RenderTextureSensor`. The page does not mention
  depth or segmentation observations. Same URL as above.
- `RayPerceptionSensorComponent3D` and `...2D` cast a fan of rays and report tagged hits; this is
  the nearest built-in thing to a lidar, not a lidar model. Same URL.

### Headless

- "If you enable Headless mode, you will not be able to collect visual observations from your
  agents." https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Package-Limitations.html
- For camera observations on a server "you'll need to set up display rendering support (e.g.
  xvfb)". https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Learning-Environment-Executable.html
- Unity staff said they do not officially support running ML-Agents headless on Linux and
  suggested `xvfb-run` (search summary of
  https://discussions.unity.com/t/how-do-i-get-visual-observations-in-headless-environment/799242).
- Whether xvfb on this machine would render on the NVIDIA GPU or in software: not verified.

---

## 4. Unity Robotics packages

- Unity-Robotics-Hub: not archived, last push 2026-09-22, 56 open issues and pull requests.
  https://api.github.com/repos/Unity-Technologies/Unity-Robotics-Hub
- The Hub's landing page was rewritten in September 2026 around "Simulation Pro", "Unity's latest
  robotics package": URDF importer, "Lidar, RGB-D and IMU sensors out of the box", ROS 2 support
  and a "Headless Linux Build Target". The older ROS-TCP tutorials were moved to an archive page
  ("This page is archived... Nothing has been deleted").
  https://raw.githubusercontent.com/Unity-Technologies/Unity-Robotics-Hub/main/README.md and
  https://raw.githubusercontent.com/Unity-Technologies/Unity-Robotics-Hub/main/ARCHIVE.md
- Simulation Pro entered early access on 2026-09-22, is "compatible with Unity 6.3 and newer", and
  "requires a Unity Industry license"; sensors listed are LiDAR, image and IMU; no price is
  published (contact sales). https://unity.com/blog/unity-simulation-pro-early-access and
  https://discussions.unity.com/t/unity-robotics-closing-the-sim2real-gap-with-simulation-pro/1736757
- The accompanying course covers "Camera, fisheye, stereo depth, time of flight, three LiDAR
  implementations, IMU"; two of its five modules need a ROS 2 environment.
  https://raw.githubusercontent.com/Unity-Technologies/Unity-Robotics-Hub/main/README.md
- URDF-Importer (the free, open one): latest tag v0.5.2, last push 2023-10-02, not archived, 36
  open issues and pull requests, Apache-2.0, badge says Unity 2020.2+.
  https://api.github.com/repos/Unity-Technologies/URDF-Importer and
  https://github.com/Unity-Technologies/URDF-Importer
- Whether URDF-Importer v0.5.2 works unmodified in Unity 6.3 or 6.7: not verified. Forum reports
  are mixed (search summary; one user reports problems on 6000.0 with URP, another reports a
  Unity 6 built-in-pipeline project working).
- Perception package (synthetic-data ground truth: labels, bounding boxes, segmentation): "This
  project has been discontinued and is no longer supported by Unity." Last push 2024-11-08; badges
  show Unity 2021.3 and 2022.1. https://github.com/Unity-Technologies/com.unity.perception and
  https://api.github.com/repos/Unity-Technologies/com.unity.perception
- Third-party sensors: UnitySensors (Field-Robotics-Japan), Apache-2.0, version 3.0.0, "made for
  Unity 2022.3 or later", last push 2026-05-05, 335 stars. Sensors: Velodyne and Livox 3-D lidars,
  RGB, RGBD, panoramic and fisheye cameras, IMU, GNSS. No 2-D lidar model is listed. The ROS part
  is a separate package ("UnitySensorsROS does not contain UnitySensors").
  https://github.com/Field-Robotics-Japan/UnitySensors and
  https://api.github.com/repos/Field-Robotics-Japan/UnitySensors

Summary of fact: the free first-party robotics pieces are either stale (URDF Importer, 2023) or
discontinued (Perception); the maintained first-party replacement is commercial and gated on the
Industry plan.

---

## 5. Unity-based research simulators

### AI2-THOR and ProcTHOR (Allen Institute for AI)

- License Apache-2.0; not archived; last push 2025-11-04; 281 open issues and pull requests.
  https://api.github.com/repos/allenai/ai2thor
- Latest PyPI release is 5.0.0, released 2022-12-13; classifiers list Python 3.5 to 3.8.
  https://pypi.org/project/ai2thor/ . Whether it installs and runs on Python 3.10 to 3.12: not
  verified.
- Install is `pip install ai2thor`; the first run downloads about 500 MB to `~/.ai2thor`. Stated
  requirements: Ubuntu 14.04+, Python 3.5+, and for Linux "X server with GLX module enabled".
  Headless: `Controller(platform=CloudRendering)`. https://ai2thor.allenai.org/ithor/documentation/
- CloudRendering renders through Vulkan and was added around version 3.5.0 (search summary of
  https://github.com/allenai/ai2thor-rearrangement/issues/30). Confirmation that it works on
  Ubuntu 24.04 with NVIDIA driver 580: not verified.
- Observations per step: `frame` (uint8 RGB), `depth_frame` (float32, "in meters"),
  instance segmentation frame, per-object masks and 2-D boxes. Depth and segmentation are off by
  default and enabled with `renderDepthImage=True`, `renderInstanceSegmentation=True`.
  https://ai2thor.allenai.org/ithor/documentation/environment-state/
- Ground truth arrives separately as `event.metadata`: per object `objectId`, `objectType`,
  `position`, `rotation`, bounding boxes, `mass`, `moveable`, `isMoving`, `pickupable`; agent
  position, rotation and camera horizon. Same URL.
- Action stepping: discrete actions such as MoveAhead; `gridSize` default 0.25 m,
  `rotateStepDegrees` default 90, `snapToGrid` default True; default image 300x300, field of view
  90. Agent modes listed: default, locobot, arm. Physics can be paused and advanced with
  PausePhysicsAutoSim and AdvancePhysicsStep.
  https://ai2thor.allenai.org/ithor/documentation/initialization/
- No lidar and no legged agent are listed on those pages. Self-motion is available only as agent
  pose in metadata. Same URLs.
- No determinism statement appears on the initialization or environment-state pages. Same URLs.
- Speed: the 2017 paper reports 70 actions per second single-threaded and 240 with 8 threads at
  300x300 on a Titan X (search summary of https://arxiv.org/pdf/1712.05474). No current
  single-GPU figure was found.
- ProcTHOR: procedurally generated interactive houses; the ProcTHOR-10K dataset is Apache-2.0 and
  loads with `prior.load_dataset("procthor-10k")`. https://procthor.allenai.org/ and
  https://github.com/allenai/procthor-10k
- Direction of the authors: the Allen Institute's February 2026 platform MolmoSpaces "uses physics
  engines (such as MuJoCo)" and says "Our earlier simulation environments relied on Unity's
  simplified physics"; it calls the AI2-THOR family "past work" and reuses its assets and scenes
  (iTHOR-120, ProcTHOR-10K). https://allenai.org/blog/molmospaces
- Scenes are indoor rooms and houses, artist-made or procedurally generated; they are not scans of
  real places, and there are no outdoor nature scenes (iTHOR-120 and ProcTHOR-10K naming from
  https://allenai.org/blog/molmospaces ; absence of outdoor scenes: not verified by an explicit
  statement).

### ThreeDWorld (TDW, MIT)

- "TDW is now in long-term support (LTS)" and "will receive only minor updates and bug fixes".
  License BSD-2-Clause. https://github.com/threedworld-mit/tdw
- Last push 2024-06-03; not archived; 22 open issues and pull requests.
  https://api.github.com/repos/threedworld-mit/tdw
- PyPI version 1.13.0.0; release date not verified. https://pypi.org/pypi/tdw/json
- Architecture: a Python controller and a Unity build that "communicate with each other over a
  TCP/IP socket". The build "is a windowed application that requires a display and a GPU".
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/install.md
- Requirements: Python 3.8+, tested on "Ubuntu 18, 20, and 22"; install `pip3 install tdw`.
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/pc.md
- On a Linux server "TDW needs an active X server, which requires sudo to start"; generating the
  xorg.conf also "requires sudo"; Unity's headless mode cannot be used because TDW renders.
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/server.md
- TDW's sensor, scene and object catalog (depth, segmentation, outdoor scenes, robots): not
  verified in this pass.

### Newer Unity-based items found

- Unity-RL-Playground, also called Gewu Playground (loongOpen): Apache-2.0, last push 2026-01-04,
  340 stars. Built on ML-Agents 1.1.0 with Python 3.10.12, recommended editor Unity 2022.3.
  Robots: humanoids (Unitree G1, H1 and others), the Unitree Go2 quadruped, a wheel-legged robot,
  Panda and UR5 arms; no hexapods. Includes a Go2 sim-to-real example over ROS 2, limited to
  Ubuntu 20 and 22, and a navigation example using Unity's AI Navigation plugin. The README gives
  no sim-to-real performance numbers. https://github.com/loongOpen/Unity-RL-Playground and
  https://api.github.com/repos/loongOpen/Unity-RL-Playground ; paper https://arxiv.org/abs/2503.05146
  (search summary).
- No Unity-based embodied-navigation simulator released in 2025-2026 with real-building scans or
  outdoor nature was found in the searches run. This is an absence of search hits, not proof.

---

## 6. Need 1: first-person sensor stream

- Color: any Unity camera; in AI2-THOR `event.frame`.
  https://ai2thor.allenai.org/ithor/documentation/environment-state/
- True metric depth, ready-made: AI2-THOR `depth_frame` is float32 "in meters". Same URL.
- True metric depth in a custom Unity project: the depth texture holds a non-linear 0-to-1 value;
  Unity's shader helper `LinearEyeDepth` converts it to eye-space distance, and the usual route is
  to write that into a float render texture and read it back (search summary of
  https://docs.unity3d.com/2020.2/Documentation/Manual/SL-DepthTextures.html and forum threads).
  A current official page describing the full readback recipe: not verified.
- Depth through ML-Agents: the sensor docs list no depth observation type.
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Learning-Environment-Design-Agents.html
- Lidar: UnitySensors has Velodyne and Livox 3-D lidar models and no listed 2-D model
  (https://github.com/Field-Robotics-Japan/UnitySensors); Simulation Pro has "three LiDAR
  implementations" behind the Industry license
  (https://raw.githubusercontent.com/Unity-Technologies/Unity-Robotics-Hub/main/README.md);
  ML-Agents ray perception gives a planar fan of raycasts with tag hits
  (https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Learning-Environment-Design-Agents.html).
- Self-motion signals: UnitySensors and Simulation Pro list an IMU (same URLs). AI2-THOR exposes
  agent pose in metadata, not an IMU.
  https://ai2thor.allenai.org/ithor/documentation/environment-state/
- Small legged robot body or floating camera: AI2-THOR's listed agent modes are default, locobot
  and arm (https://ai2thor.allenai.org/ithor/documentation/initialization/). A legged body would
  be a custom Unity project.

## 7. Need 2: discrete actions stepped from Python

- AI2-THOR: one Python call per action, returning an event with images and metadata.
  https://ai2thor.allenai.org/ithor/documentation/
- ML-Agents: `env.set_actions()` then `env.step()`; details in section 3.
- ThreeDWorld: Python controller to Unity build over TCP/IP.
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/install.md
- Per-step cost: only the 2017 AI2-THOR figure (70 actions per second, one thread, 300x300, Titan
  X; search summary of https://arxiv.org/pdf/1712.05474). At that rate 50,000 ticks is roughly 12
  minutes; this is arithmetic on a 2017 number, not a measurement on this machine.

## 8. Need 3: exact repeatability

Physics, built-in (PhysX):

- "Using a fixed step is crucial for more reproducible physics behavior (though true determinism
  with PhysX has other challenges)." The same page documents `Physics.simulationMode =
  SimulationMode.Script` and `Physics.Simulate(fixedStep)` for manual stepping.
  https://docs.unity.com/en-us/engine/6000.5/manual/physics-section/physics-overview/physics-optimization/cpu/manual-simulation
- "Enable Enhanced Determinism: Simulation in the scene is consistent regardless the actors
  present, provided that the game inserts the actors in a deterministic order. This mode sacrifices
  some performance". That is the only determinism statement on the physics settings page.
  https://docs.unity.com/en-us/engine/6000.3/manual/unity-editor/editor-settings-reference/comp-manager-group/class-physics-manager
- Developers report PhysX in Unity can be deterministic on the same machine with "a lot of traps
  to be avoided", and no known cross-machine solution (search summary of
  https://discussions.unity.com/t/fully-deterministic-physics/910507).
- Unity's support article says 2-D physics can be deterministic on the same machine but not across
  machines (search summary of
  https://support.unity.com/hc/en-us/articles/360015178512-Determinism-with-2D-Physics).

Physics, DOTS packages:

- Unity Physics (package 1.4.7) "provides a deterministic rigid body dynamics system and spatial
  query system". https://docs.unity3d.com/Packages/com.unity.physics@1.4/manual/index.html
- Its design page calls it "completely deterministic" and stateless: "Unity Physics forgoes this
  caching in favor of simplicity and control."
  https://docs.unity3d.com/Packages/com.unity.physics@6.5/manual/design.html
- Cross-platform (different CPU) determinism for Unity Physics depends on the Burst compiler and
  was promised but not confirmed delivered in the forum threads seen (search summary of
  https://discussions.unity.com/t/state-of-determinism-in-unity/867770).
- Havok Physics for Unity (package 1.4.2, binary-only, bundled Havok 2021.2): its manual index says
  behavior is "similar but not identical" to Unity Physics and makes no determinism statement.
  https://docs.unity3d.com/Packages/com.havok.physics@1.4/manual/index.html
- Unity Physics and Havok are entity-based (DOTS). The ArticulationBody component used by the URDF
  importer belongs to the built-in PhysX path (search summary of
  https://docs.unity.com/en-us/engine/6000.5/script-reference/unityengine/articulationbody), so a
  URDF robot and the documented-deterministic engine do not combine directly. Whether Unity
  Physics has an equivalent articulation solver: not verified.

Rendered images:

- No Unity documentation stating that the same scene and camera produce bit-identical images
  across runs was found. Not verified either way.
- Temporal anti-aliasing blends a history buffer with the current frame (search summary of
  https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@14.0/api/UnityEngine.Rendering.Universal.TemporalAA.Settings.html),
  so image output can depend on previous frames unless such effects are off.

Simulators:

- AI2-THOR's documentation pages read contain no determinism statement.
  https://ai2thor.allenai.org/ithor/documentation/initialization/
- ML-Agents accepts a `seed` for the environment; its limitations page does not mention
  determinism. https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Python-LLAPI.html
  and https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Package-Limitations.html

## 9. Need 4: rich, realistic worlds

Indoor:

- Ready-made and interactive: AI2-THOR (iTHOR-120 rooms) and ProcTHOR-10K houses, Apache-2.0,
  synthetic. https://allenai.org/blog/molmospaces and https://github.com/allenai/procthor-10k
- Scanned meshes: Unity's glTFast package imports .gltf and .glb at runtime or in the editor, with
  Draco and KTX support through extra packages (search summary of
  https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.10/manual). No ready-made Unity
  loader or simulator for the Matterport, HM3D or Replica scan datasets was found; those datasets'
  own license terms were not checked. Not verified.
- Gaussian splats: UnityGaussianSplatting (Aras Pranckevicius), MIT for the plugin code, version
  2.0.0 published 2026-11-02 and "loads .ply and .spz files directly". Works on D3D12, Metal or
  Vulkan only (Linux through Vulkan; OpenGL is not supported). Stated to work in Unity 6000.0,
  6000.3, 6000.6 and 7000.0. GPU memory is 44 bytes per splat in sorted mode (about 270 MB for a
  6.1-million-splat scene, by arithmetic). The author is "not planning any significant further
  development". The page says nothing about collision or physics for splats.
  https://github.com/aras-p/UnityGaussianSplatting and
  https://api.github.com/repos/aras-p/UnityGaussianSplatting/releases?per_page=3
- Inference, not a sourced fact: a splat scene would therefore need a separate collision mesh for
  a body to walk in it, and its depth output would need checking (the page says only that the
  stochastic mode uses "depth writes without sorting").

Outdoor nature:

- Unity's own Terrain Demo Scenes (HDRP and URP versions, on the Asset Store): a 4x4 tiled terrain
  at 4,000 units, SpeedTree trees, instanced grass, a lake; announced 2022-02-18 for Unity 2021.2.
  Price and license not stated on the blog; compatibility with Unity 6: not verified.
  https://unity.com/blog/games/experience-the-new-unity-terrain-demo-scenes-for-hdrp-and-urp
- Asset Store nature packs exist in free and paid forms, for example "Free Low Poly Nature Forest"
  (latest release 2025-10-10) and "Low Polygon Nature Demo Pack" (2025-04-30, Unity 6000.0.28)
  (search summary of https://assetstore.unity.com/packages/3d/environments/landscapes/free-low-poly-nature-forest-205742
  and https://assetstore.unity.com/packages/3d/environments/landscapes/low-polygon-nature-demo-pack-317862).
  Prices of realistic paid packs and of procedural terrain tools: not verified.
- No ready-made research simulator on Unity with outdoor nature and a Python step interface was
  found; outdoor worlds would be built in the editor.

Asset Store license terms (last updated 2024-12-04):

- Users may not "use the Unity Asset Store or Assets for purposes such as training an artificial
  intelligence or machine learning model" "without the express consent from the Provider and/or
  Unity", including use "as inputs for artificial intelligence or machine learning model
  programs", "whether for commercial or non-commercial purposes". https://unity.com/legal/as-terms
- Unity support: "All content sold or distributed on the Unity Asset Store cannot be used to train
  AI/ML (Artificial Intelligence/Machine Learning) models."
  https://support.unity.com/hc/en-us/articles/16455448218516-Can-I-use-assets-to-train-AI-models
- A Unity staff forum reply lists reinforcement learning and simulation inside your own project as
  allowed (search summary of
  https://discussions.unity.com/t/new-terms-of-service-is-unity-restricting-local-ai-tools-and-ai-training/1724661 ;
  informal, not binding).
- Whether a learner that consumes rendered images of Asset Store scenery counts as using assets
  "as inputs" to a machine-learning program: not verified; the written clause is broad.
- Standard assets may be installed on unlimited computers owned by the user; editor-extension
  assets are licensed per seat, maximum 2 computers. https://unity.com/legal/as-terms

## 10. Need 5 and need 6: moving things, and ground truth

- AI2-THOR objects carry `moveable`, `isMoving`, `pickupable` and open/close state fields, with a
  documentation section for object movement and object state changes.
  https://ai2thor.allenai.org/ithor/documentation/environment-state/ and
  https://ai2thor.allenai.org/ithor/documentation/
- Self-moving agents: Unity's AI Navigation plugin is used for autonomous route planning in the
  Unity-RL-Playground navigation example. https://github.com/loongOpen/Unity-RL-Playground
- Ready-made animals or people in AI2-THOR or ThreeDWorld: not verified. In a custom Unity project
  these would be animated Asset Store characters, subject to the Asset Store clause above.
- Unity's general rigid-body, joint and animation features were not individually source-checked
  in this pass: not verified.
- Ground truth: AI2-THOR returns object identities and poses in `event.metadata`, separate from
  the image arrays, so a harness can withhold it from the learner.
  https://ai2thor.allenai.org/ithor/documentation/environment-state/
- In a custom project, ground truth would be sent over an ML-Agents side channel or a custom
  socket (https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Python-LLAPI.html);
  the first-party labeling package for this (Perception) is discontinued
  (https://github.com/Unity-Technologies/com.unity.perception).

## 11. Need 7 and need 8: throughput, and the path to a real legged robot

Throughput and headless: see sections 2, 3, 5 and 12. The only true display-less rendering path
that is free is AI2-THOR's CloudRendering platform.

Legged robot path:

- URDF import: URDF-Importer v0.5.2 (stale since 2023-10-02) turns each link into an
  ArticulationBody (search summary of https://github.com/Unity-Technologies/URDF-Importer and
  Unity blog). A newer drag-and-drop URDF importer exists only in Simulation Pro (Industry
  license). https://unity.com/blog/unity-simulation-pro-early-access
- Physics for articulated bodies: "Articulations are solved by a Featherstone solver that works in
  reduced coordinates" (search summary of
  https://docs.unity.com/en-us/engine/6000.5/script-reference/unityengine/articulationbody).
  The physics settings offer a Temporal Gauss Seidel solver with "better convergence and a better
  handling of high-mass ratios".
  https://docs.unity.com/en-us/engine/6000.3/manual/unity-editor/editor-settings-reference/comp-manager-group/class-physics-manager
- Evidence on walking quality: no benchmark of Unity foot contact or of policy transfer to
  hardware was found. A Korean institute case study says ArticulationBody was used so that
  "inertia and contact were computed together" (https://unity.com/blog/unity-simulation-pro-early-access).
  The Allen Institute describes its earlier Unity work as relying on "Unity's simplified physics"
  (https://allenai.org/blog/molmospaces).
- Existing small-quadruped work in Unity: Unity-RL-Playground trains a Unitree Go2 and ships a
  sim-to-real example over ROS 2 (which this machine does not have), with no published transfer
  numbers. https://github.com/loongOpen/Unity-RL-Playground
- Robot models: Unitree publishes URDF files for its robots in unitree_ros (search summary of
  https://github.com/unitreerobotics). Open hexapod URDFs exist outside Unity, for example Kraby
  and PhantomX (search summary of https://kraby.readthedocs.io/en/stable/urdf_description/ and
  https://index.ros.org/r/phantomx_description/). No Unity project with a hexapod was found.

## 12. Runs on this machine?

Machine: Ubuntu 24.04, RTX 4070 SUPER 12 GB, NVIDIA driver 580, Python 3.10 to 3.12 with uv, no
root, no Docker, no Conda, no ROS.

| Piece | Verdict | Basis |
|---|---|---|
| Unity Hub | Installable without root as an AppImage (Flatpak needs flatpak already present) | https://docs.unity.com/en-us/hub/install-hub-linux |
| Unity Editor | Supported OS and GPU driver. Needs a GNOME desktop session on X11 or Wayland for normal use, and a sign-in through the Hub for a Personal license. Whether its system libraries are present without apt: not verified | https://docs.unity.com/en-us/engine/6000.3/manual/get-started/install-and-upgrade/getting-started-installing-unity/system-requirements , https://docs.unity.com/en-us/hub/manage-license |
| Editor with no display | Runs only with a null graphics device (no rendering); the container Headless Editor excludes Personal licenses | https://docs.unity.com/en-us/engine/6000.7/manual/building-and-publishing/docker/introduction |
| Built player, with camera images, no display | Not supported out of the box. Needs an X display; ML-Agents points to xvfb. A GPU-backed X server needs sudo to start (per ThreeDWorld's guide). The display-less build target is in Simulation Pro (Industry license) | https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/manual/Learning-Environment-Executable.html , https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/server.md , https://unity.com/blog/unity-simulation-pro-early-access |
| Built player, no images | Yes: `-batchmode -nographics` | https://docs.unity.com/en-us/engine/current/manual/platform-specific/dedicated-server/desktop-headless-mode |
| ML-Agents Python side | Only Python 3.10.1 to 3.10.12; docs assume Conda; old numpy, protobuf and grpcio pins | https://pypi.org/pypi/mlagents-envs/json |
| AI2-THOR | pip install, no root; display-less through CloudRendering (Vulkan). Not confirmed on Ubuntu 24.04, driver 580, or Python above 3.8 | https://ai2thor.allenai.org/ithor/documentation/ , https://pypi.org/project/ai2thor/ |
| ThreeDWorld | Needs an active X server, which its docs say requires sudo; tested only up to Ubuntu 22 | https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/server.md |

Whether this machine already has a running desktop session or X server (which would change several
rows) was not checked, because nothing was run.

Display-less rendering therefore needs one of: (a) AI2-THOR's CloudRendering build with a working
NVIDIA Vulkan driver; (b) an existing X or Wayland session on the machine that a player can attach
to through DISPLAY; (c) xvfb if already installed, GPU use not verified; (d) the Simulation Pro
headless target under an Industry license.

## 13. Known pain points reported by users or stated by the projects

- ML-Agents Python package is pinned to Python 3.10.1 to 3.10.12 and old numpy, protobuf and
  grpcio; PyPI release is from 2024-10-05 while the Unity package moved on to 4.1.0.
  https://pypi.org/pypi/mlagents-envs/json and
  https://docs.unity3d.com/Packages/com.unity.ml-agents@4.1/changelog/CHANGELOG.html
- Headless Linux with camera observations is not officially supported by ML-Agents; a user hit an
  environment connection timeout under xvfb (search summary of
  https://discussions.unity.com/t/how-do-i-get-visual-observations-in-headless-environment/799242).
- First-party robotics packages went stale or were discontinued, and the replacement is
  commercial (section 4).
- AI2-THOR's last PyPI release is four years old with 281 open issues, and its authors' new
  platform moved to MuJoCo (section 5).
- ThreeDWorld is in long-term support with minor fixes only and needs sudo for an X server on
  servers (section 5).
- PhysX determinism is hedged by Unity's own manual (section 8).
- Asset Store terms restrict machine-learning use of assets (section 9).
- Licensing for non-game use is plan-gated and has changed recently (terms updated 2026-11-16)
  (section 2).
- Engine churn: Unity 7 with a new runtime core is due in early 2027 (section 2).
- One AI2-THOR user reported a CloudRendering run taking nearly 4 hours (search summary of
  https://github.com/allenai/ai2thor-rearrangement/issues/43 ; anecdotal).

## 14. Real strengths found

- Actively developed engine with official Ubuntu 24.04 and NVIDIA support for both editor and
  player (section 2).
- ML-Agents is still maintained by Unity (commits in October 2026, release 4.1.0 in July 2026),
  Apache-2.0, with a documented Python step interface, manual stepping and side channels
  (section 3).
- AI2-THOR gives, from one pip install and with no editor, exactly the observation shape the
  project wants indoors: color, float32 metric depth, segmentation, discrete actions, and separate
  ground-truth metadata, plus a display-less render mode (section 5).
- Large asset ecosystem and a working Gaussian-splat renderer that reads .ply and .spz (section 9).
- A documented-deterministic physics package exists (Unity Physics), though not on the same
  component path as URDF articulations (section 8).
- An open Unity platform already trains a Unitree Go2 (section 5).

## 15. Unreal Engine and Godot on the same needs (brief)

Unreal Engine:

- SPEAR ("A Simulator for Photorealistic Embodied AI Research"), MIT code and CC0 assets, listed
  for ECCV 2026. A Python library that controls Unreal applications in frame transactions
  (`begin_frame` / `end_frame`); claims 1920x1080 images "at 73 frames per second" from one
  instance; demos use Epic sample projects including CitySample and ElectricDreams, a quadruped
  from GameAnimationSample, and co-simulation with MuJoCo. Headless Linux is not mentioned on the
  page. https://github.com/spear-sim/spear
- Unreal's license was updated on 2026-12-10 for Unreal Engine 5.9; a secondary report says the
  company revenue threshold for needing seat licenses rose to $10 million and royalties stay at 5%
  after a product's first $1 million. Education and research terms and seat price: not verified
  (Epic's license page returned HTTP 403).
  https://www.gamingonlinux.com/2026/12/epic-games-get-more-generous-with-the-new-unreal-engine-5-9-eula/
- Other Unreal platforms seen only as search hits: VirtualEnv (https://arxiv.org/abs/2601.07553)
  and Unreal Robotics Lab (https://arxiv.org/html/2504.14135v1) (search summary).
- Same-needs comparison from what was read: clearly stronger on ready-made photoreal outdoor
  sample worlds and on license clarity for non-game use (per the secondary report); not shown to
  be better on determinism, headless Linux without root, or legged-robot physics. Not verified
  beyond the pages cited.

Godot:

- Godot RL Agents: MIT, targets Godot 4, provides "An interface between games created in the Godot
  Engine and Machine Learning algorithms running in Python" with wrappers for StableBaselines3,
  Sample Factory, RLlib and CleanRL; 19 open issues. Camera or depth sensors, headless support,
  and latest release date are not stated on the page. https://github.com/edbeeching/godot_rl_agents
- Same-needs comparison: clearly better on license (the bridge is MIT; the engine's own license
  was not re-checked in this pass); no ready-made realistic worlds, lidar, URDF path or research
  simulators were found, so it starts further back on needs 1, 4 and 8. Not verified beyond the
  page cited.

## 16. Things this pass could not verify

- Exact 6.7 build number; where the Hub installs editors on Linux; editor library dependencies
  without apt.
- Whether a Personal or Student plan covers this project's research use.
- Any current steps-per-second figure for ML-Agents or AI2-THOR on comparable hardware.
- Bit-identical rendering across runs in Unity.
- AI2-THOR on Python 3.10 to 3.12, Ubuntu 24.04, NVIDIA driver 580.
- URDF-Importer v0.5.2 in Unity 6.3 or 6.7.
- ThreeDWorld's sensor and scene catalog and its PyPI release date.
- Prices of realistic outdoor Asset Store packs and terrain tools.
- Whether this machine has a running display server.
