# Indoor simulators built on scans of real buildings or modelled real homes: options for egocentric perception experiments

State of the field checked on 2026-12-15.

## What the author should know from this angle

The only simulators here that show the learner real places are the ones that load 3-D scans of real buildings,
and the one that does that as a fast, headless Python library is Habitat-Sim. Habitat-Sim was frozen this year:
its last release is v0.3.4 (2026-05-07), Meta has stopped maintaining it, and the GitHub repository is now
archived (read-only), so choosing it means choosing a finished tool rather than a living one. A scan of a real
building is a single frozen mesh: nothing in it moves or responds, so every change the learner sees is caused
by its own motion unless objects or animated people are added on top. The simulators whose worlds do respond
(doors open, objects push, things break) are all hand-modelled or procedurally generated homes rather than
scans: AI2-THOR, MolmoSpaces, ManiSkill with the ReplicaCAD apartment, OmniGibson. On this workstation the
no-root rule and the 12 GB graphics card decide a lot: ThreeDWorld is blocked (it needs an X server started
with sudo), everything built on NVIDIA Isaac Sim is below the documented 16 GB minimum, and Habitat-Sim has no
pip wheel, so it needs either a user-space conda-compatible tool or a source build that is missing headers
here. No candidate ships a small quadruped or hexapod with a stock gait in a real-scan scene; the practical
first step everywhere is a "floating sensor" body moved by discrete actions.

## How each candidate was judged

The experiment harness needs nine things, and each section below reports against them: (1) an egocentric
sensor stream (colour, depth, 2-D lidar, self-motion); (2) a small discrete action alphabet; (3) synchronous
single-tick stepping from Python, headless; (4) reproducible runs; (5) things that move on their own and
things that respond to the agent; (6) ground truth kept away from the learner; (7) cheap ticks for runs of tens
of thousands of ticks; (8) a path to the physical robot (lidar and depth camera models, robot import from the
URDF robot description format); (9) licence and access.

Facts about the workstation were read from the machine today, without installing anything:

- Graphics card: NVIDIA GeForce RTX 4070 SUPER, 12282 MiB, driver 580.178.04.
- Present: gcc 13.3, make, git, uv, Python 3.10 to 3.13, Xvfb, `libEGL.so.1`, `libEGL_nvidia.so.0`,
  `libGLX_nvidia.so.0`, `libvulkan.so.1`, the NVIDIA EGL vendor file `/usr/share/glvnd/egl_vendor.d/10_nvidia.json`,
  the NVIDIA Vulkan driver file `/etc/vulkan/icd.d/nvidia_icd.json`, and `/etc/vulkan/implicit_layer.d/nvidia_layers.json`.
- Absent: conda, micromamba, Docker, ninja, the EGL and OpenGL development headers (`/usr/include/EGL`,
  `/usr/include/GL`), and the development symlink `libEGL.so`. The `cmake` command in `~/.local/bin` is broken
  (it fails with "No module named 'cmake'"). No `DISPLAY` is set.

## Summary table

"Real world" says how the scenes relate to real places. "Moves / responds" says whether anything in the stock
scenes changes without the agent or because of the agent.

| Candidate | Real world | Moves / responds | 2-D lidar | Legged body | Installs here without root | Maintained |
|---|---|---|---|---|---|---|
| Habitat-Sim with HM3D, Matterport3D, Gibson, Replica | scans of real buildings | no, static mesh; objects and people can be added | no (depth only; a 360-degree depth sensor exists) | cylinder by default; robots load from URDF | no wheel; needs micromamba or a source build with workarounds | frozen at v0.3.4, archived |
| Habitat-Sim with ReplicaCAD or HSSD | artist models of real interiors | doors, drawers, cabinets, loose objects | same | same | same | same |
| Habitat 3.0 (animated people, Spot robot) | HSSD modelled interiors | scripted walking people | same | Spot quadruped model | same | same |
| Habitat-GS | Gaussian-splat scenes (capture method not stated) | animated people as obstacles | same | same | source build with CUDA | active (2026-12) |
| iGibson 2.2 | real scans (static) plus 15 interactive homes | yes in the 15 interactive homes | yes, 1-beam and 16-beam | not checked | builds from source, needs EGL headers | stale since 2023 |
| OmniGibson / BEHAVIOR-1K | artist-built, 50 scenes | yes, fully interactive | yes | none | Isaac Sim by pip; below 16 GB minimum | very active |
| AI2-THOR (iTHOR, RoboTHOR, ProcTHOR) | hand-modelled rooms; RoboTHOR copies real apartments | yes, 125 object types | no | none | pip; Vulkan headless mode | dormant since 2025-05 |
| MolmoSpaces | hand-crafted and generated homes | yes, articulated | not built in | Unitree G1 humanoid | pip or uv | very active |
| ThreeDWorld | hand-built scenes | yes | no | none | BLOCKED: X server needs sudo | stale since 2024-05 |
| ManiSkill 3 on SAPIEN | ReplicaCAD, AI2-THOR, RoboCasa scenes | yes | no | ANYmal C, Unitree Go2, H1, G1 | pip; Vulkan files already present | active (2026) |
| Isaac Sim / Isaac Lab with Matterport3D scans | scans of real buildings | static scan | yes (ray-traced lidar) | first-class | pip, but below 16 GB minimum | very active; the scan add-ons are stale |
| Matterport3D Simulator | real photographs | nothing moves | no | none (hops between photo points) | Docker | stale since 2021 |

## 1. Habitat-Sim and Habitat-Lab

**What it is.** Habitat-Sim is a C++ simulator with Python bindings that renders 3-D scans of indoor spaces and
simulates rigid bodies with the Bullet physics engine; Habitat-Lab is the Python task library on top of it.
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)

**How it models the real world.** It loads scans of real buildings: built-in support for HM3D, Matterport3D,
Gibson and Replica, plus artist-made sets (HSSD, ReplicaCAD).
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)

**Maintenance.** The README of both repositories opens with: "Beyond v0.3.4 this project is no longer receiving
official active development or maintenance by Meta internal teams. Please feel free to continue forking and
developing the software independently."
(sources: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md ,
https://raw.githubusercontent.com/facebookresearch/habitat-lab/main/README.md)
The last release of both is v0.3.4, dated 2026-05-07.
(sources: https://github.com/facebookresearch/habitat-sim/releases ,
https://github.com/facebookresearch/habitat-lab/releases)
GitHub reports the habitat-sim repository as archived; the page banner gives the archive date as 26 Oct 2026.
Habitat-Lab is not archived. (sources: https://api.github.com/repos/facebookresearch/habitat-sim ,
https://github.com/facebookresearch/habitat-sim , https://api.github.com/repos/facebookresearch/habitat-lab)

**Sensors.** Colour, depth and semantic cameras; camera models are pinhole, orthographic, fisheye and
equirectangular (a full 360-degree panorama); there is also an audio sensor. There is no lidar or range-scan
sensor class. (source: https://aihabitat.org/docs/habitat-sim/habitat_sim.sensor.html)
The README lists "RGB-D cameras, egomotion sensing" and names two optional noise models: a depth noise model
(Redwood) and noisy motion controls (PyRobot).
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
Inference, not tested: one row of an equirectangular depth image is a 360-degree range scan, which is the
closest stand-in for the robot's 2-D lidar. There is no IMU sensor; the simulator knows the agent pose exactly,
so odometry would be computed from pose differences on the harness side.

**Actions.** The default agent has exactly three discrete actions: `move_forward` by 0.25 m, `turn_left` by
10 degrees and `turn_right` by 10 degrees. The default body is a cylinder 1.5 m tall with radius 0.1 m; both
are configurable.
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/src_python/habitat_sim/agent/agent.py)
Robots load from URDF; the README names the Fetch mobile manipulator, the Franka arm and the AlienGo quadruped.
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)

**Stepping.** It is a Python library: the example builds a `habitat_sim.Simulator` object in-process and steps
it; headless rendering uses EGL and the README tells remote users to unset `DISPLAY`.
(sources: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md ,
https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)

**Reproducibility.** A maintainer answered a user who got identical colour and depth images across different
seeds: "If you don't have a noise model enabled the random seed doesn't influence rendering."
(source: https://github.com/facebookresearch/habitat-sim/issues/1383)
No statement was found that two runs are byte-identical; that has to be measured.

**What moves.** A scan is delivered as one mesh file per scene plus a navigation mesh (for HM3D:
`<scene>.basis.glb` and `<scene>.basis.navmesh`), so nothing in a raw scan moves.
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)
Habitat describes a scene as "a static stage and a variable number of objects".
(source: https://huggingface.co/datasets/hssd/hssd-hab/raw/main/README.md)
Dynamic content can be added in three ways: rigid objects (for example the YCB object set) dropped into any
scene and simulated by Bullet; articulated furniture in ReplicaCAD and HSSD (doors, drawers, cabinets);
animated people from Habitat 3.0 (section 3).
(sources: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md ,
https://aihabitat.org/datasets/replica_cad/)

**Ground truth.** Semantic labels come from a separate semantic sensor that is only present if it is added to
the agent's sensor list, so the learner's observation can simply omit it.
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)

**Tick cost.** The README claims "several thousand frames per second" single-threaded on Matterport3D scenes,
over 8,000 steps per second for a Fetch robot in ReplicaCAD at 128 by 128 pixels with physics, and shows a
sample run of 311.7 frames per second at 640 by 480.
(source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)

**Installing on this workstation.** This is the weak point.
- There is no usable pip wheel. The `habitat-sim` entry on the Python package index is a 2023 placeholder
  (0.2.4.dev20230403) with no Linux wheel. (source: https://pypi.org/pypi/habitat-sim/json)
- The recommended install is conda. The release channel's newest package is 0.3.3, built for Python 3.9 only,
  Linux 64-bit, including a headless variant with Bullet.
  (source: https://api.anaconda.org/package/aihabitat/habitat-sim)
  The nightly channel's newest package is 0.3.3.2026.10.26, built for Python 3.10 and 3.11.
  (source: https://api.anaconda.org/package/aihabitat-nightly/habitat-sim)
- Conda is not installed here. micromamba is described by its own documentation as "a fully statically-linked,
  self-contained, executable" that is "typically installed to ~/.local/bin/micromamba"; the page shows no sudo
  step. (source: https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html)
  Not tested here.
- The alternative is `pip install . --no-build-isolation` from a source checkout, which needs Python 3.9 or
  newer and cmake 3.22 or newer, and the instructions install EGL development packages with `sudo apt-get`
  (`libegl1-mesa-dev` and others).
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/BUILD_FROM_SOURCE.md)
  The build looks for the header `EGL/egl.h` and a library named `EGL`
  (source: https://raw.githubusercontent.com/mosra/magnum/master/modules/FindEGL.cmake);
  neither the header nor the `libEGL.so` development symlink exists on this machine, so a source build needs
  those supplied in user space. Not tested.
- Habitat-Lab itself is a pure-Python wheel on the package index (version string 0.3.320260507, uploaded
  2026-05-07). (source: https://pypi.org/pypi/habitat-lab/json)

**Licence.** Code is MIT. (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
Each scene dataset has its own terms, below.

**Fit against the nine needs.** Sensors: colour and depth yes, lidar by derivation, no IMU. Discrete actions:
built in. Stepping: in-process library. Reproducible: plausible, unmeasured. Dynamics: must be added.
Ground truth: separable. Tick cost: the lowest of any candidate. Robot path: weak (no lidar model, no
structured-light depth model, body is a sliding cylinder). Licence: fine for research.

## 2. Scene datasets that Habitat-Sim loads

### HM3D (Habitat-Matterport 3D Research Dataset)

- 1,000 scans of "building-scale residential, commercial, and civic spaces generated from real-world
  environments". (source: https://aihabitat.org/datasets/hm3d/)
- Access: create a free Matterport account, open Settings, then Developer Tools, and under "Habitat -
  Matterport 3D Research Dataset" choose Request Access and complete a form. "For academic, non-commercial
  purposes only." (source: https://matterport.com/habitat-matterport-3d-research-dataset)
- The download utility then needs a Matterport API token id and secret.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)
- Licence: the Matterport academic-use agreement. Non-commercial academic use only; the recipient must give
  name, email address and academic institution; trying to identify the address or owner of a scanned place is
  forbidden. (source: https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data)
  THIS IS A GATED DATASET: it needs an account, a request form and personal details.
- Size in Habitat format (version 0.2): training set 27 GB, validation 3.3 GB, 10-scene mini validation
  390 MB. (source: https://github.com/matterport/habitat-matterport-3dresearch)
  Habitat-Lab lists the whole dataset as 130 GB.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-lab/main/DATASETS.md)

### HM3D-Semantics

- Version 0.2 labels 216 of the HM3D buildings: 142,646 object instances across 3,100 rooms, mapped to 40
  categories. Same access route as HM3D. (source: https://aihabitat.org/datasets/hm3d-semantics/)
- Useful to the scoring side as object identity ground truth. The labels are painted on the same static mesh:
  they do not make objects movable.

### Matterport3D

- 90 building-scale scenes, 10,800 panoramic views, 194,400 colour-and-depth images.
  (source: https://niessner.github.io/Matterport/)
- Access: fill in and sign the Terms of Use form and email it to the dataset maintainers; a download script is
  sent back. THIS IS A GATED DATASET needing a signed agreement.
  (sources: https://niessner.github.io/Matterport/ ,
  https://raw.githubusercontent.com/StanfordVL/GibsonEnv/master/gibson/data/README.md)
- The Habitat documentation says the download script needs Python 2.7.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)
- Derived data is under the Matterport3D Terms of Use and a Creative Commons non-commercial share-alike
  licence. (source: https://raw.githubusercontent.com/facebookresearch/habitat-lab/main/README.md)
- One example Matterport3D scene downloads with the Habitat utility without a form.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)

### Gibson

- 572 scanned spaces with 1,440 floors: "households, offices, hotels, venues, museums, hospitals, construction
  sites". (source: https://raw.githubusercontent.com/StanfordVL/GibsonEnv/master/gibson/data/README.md)
- Access: a web form that shows the licence agreement and then the data, with a separate download prepared
  for Habitat-Sim. GATED by a form.
  (source: https://raw.githubusercontent.com/StanfordVL/GibsonEnv/master/gibson/data/README.md)
- The original Gibson simulator software is obsolete: last release 0.3.1 in 2018, installation instructions
  recommend Python 3.5 and Docker.
  (sources: https://github.com/StanfordVL/GibsonEnv/releases ,
  https://raw.githubusercontent.com/StanfordVL/GibsonEnv/master/README.md)
  Use the scans through Habitat-Sim, not through the original software.

### Replica

- 18 "high quality reconstructions of a variety of indoor spaces" with dense geometry, high-dynamic-range
  textures and semantic labels; each scene ships a `habitat/` folder ready for Habitat-Sim.
  (source: https://github.com/facebookresearch/Replica-Dataset)
- Access: a download script in the repository; no application step is described.
  (source: https://github.com/facebookresearch/Replica-Dataset)
- Licence: "Replica Dataset Research Terms", use "only in connection with a research or educational purpose
  that is non-commercial".
  (source: https://raw.githubusercontent.com/facebookresearch/Replica-Dataset/main/LICENSE)
- This is the quickest way to real scanned rooms without paperwork, but the rooms are small and static.

### ReplicaCAD

- An "artist recreation of the scanned 'FRL apartment' variations from the Replica dataset": one empty
  apartment, 6 staged variations, 84 furniture rearrangements, with articulated furniture defined in URDF;
  doors, drawers and cabinets open and close. Licence CC BY 4.0. Download by the Habitat utility or from
  Hugging Face, no gate. (source: https://aihabitat.org/datasets/replica_cad/)
- Size 123 MB. (source: https://raw.githubusercontent.com/facebookresearch/habitat-lab/main/DATASETS.md)
- It models one real apartment rather than scanning it. It is the smallest world that both resembles a real
  place and responds to the agent.

### HSSD (Habitat Synthetic Scenes Dataset)

- 211 "human-authored" home interiors with more than 18,000 object models; the card says it "represents real
  interiors". Licence CC BY-NC 4.0. On Hugging Face behind a click-through that acknowledges the licence.
  (source: https://huggingface.co/datasets/hssd/hssd-hab/raw/main/README.md)
- The scenes were designed in the Floorplanner interior design tool. (source: https://arxiv.org/abs/2306.11290)
- Version 0.3.0 adds 202 fully articulated scenes (161 public) where drawers, cabinets and appliances open and
  close. (source: https://huggingface.co/datasets/hssd/hssd-hab/raw/main/README.md)
- These are modelled homes, not scans. Every object is a separate movable model, which is exactly what scans
  lack.

### Others

- ScanNet scans load after converting each mesh to the glTF format.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)
- Three Habitat test scenes, including a 3-D model of a real castle hall under a Creative Commons Attribution
  licence, download with no agreement and are enough for a first smoke test.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
- Habitat-ready copies of the AI2-THOR scene families (iTHOR, RoboTHOR, ProcTHOR) exist on Hugging Face.
  (source: https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md)

## 3. Habitat 3.0: animated people and the Spot robot

- Habitat 3.0 is a set of features inside Habitat-Sim and Habitat-Lab for "collaborative human-robot tasks in
  home environments". (source: https://arxiv.org/abs/2310.13724)
- People are an articulated skeleton with a skinned surface mesh; body shapes come from the SMPL-X body model;
  12 base models are provided; walking replays a recorded walking clip along a planned path. The skeleton is
  used for collision checks. (source: https://arxiv.org/html/2310.13724)
- The robot in the paper is the Boston Dynamics Spot quadruped; its base is commanded with a two-number
  velocity (forward speed and turn rate), not discrete actions. (source: https://arxiv.org/html/2310.13724)
- The two tasks are social navigation (find and follow a person at a safe distance) and social rearrangement.
  (source: https://aihabitat.org/habitat3/)
- Reported speed on the paper's hardware: robot alone 245 frames per second, person alone 188, robot plus
  person 136, and 1,191 with 16 environments on one graphics card. (source: https://arxiv.org/html/2310.13724)
- Scenes are HSSD (37 training, 12 validation, 10 test). (source: https://arxiv.org/html/2310.13724)
- Meaning for this project: this is the ready-made source of "things that move on their own" inside Habitat.
  The people replay recorded motion along planned paths, so they presumably do not react to being pushed
  (an inference from the design, not tested).

## 4. Habitat-GS: Habitat with Gaussian-splat scenes

- A "navigation-centric embodied AI simulator extended from Habitat-Sim" that renders 3-D Gaussian-splat
  scenes and adds drivable Gaussian-splat people that act as moving obstacles; published at the ECCV 2026
  conference. (sources: https://arxiv.org/abs/2604.12626 ,
  https://link.springer.com/chapter/10.1007/978-3-032-37556-8_17)
- Code is public and active: latest commit 2026-12-12. (source: https://github.com/zju3dv/habitat-gs/commits.atom)
- 129 scenes: 65 reconstructed by the authors and 64 taken from the InteriorGS dataset; about 27 GB for the
  scenes; metadata licence Apache 2.0; not gated. The dataset card does not say how the 65 scenes were
  captured. The animated people need the SMPL and SMPL-X body models, which the user must obtain under their
  own licences. (source: https://huggingface.co/datasets/RukawaY/gs_scenes)
- Install is a source build with CUDA enabled in a conda environment with Python 3.12; a browser tool turns a
  user's own Gaussian-splat capture into a navigable scene.
  (source: https://raw.githubusercontent.com/zju3dv/habitat-gs/main/README.md)
- Meaning: the only actively developed descendant of Habitat-Sim found, and a route to "scan my own room and
  walk the agent through it". The same source-build obstacle as Habitat-Sim applies, plus a CUDA toolchain.

## 5. iGibson

- A Bullet-based simulator with "fifteen fully interactive high quality scenes, hundreds of large 3D scenes
  reconstructed from real homes and offices"; it lists "1-beam and 16-beam LiDAR" among its features, so it
  has a built-in 2-D lidar. (source: https://raw.githubusercontent.com/StanfordVL/iGibson/master/README.md)
- The real-scan scenes come from the Gibson, Stanford 2D-3D-Semantics and Matterport3D datasets, each behind
  its own form. (source: https://raw.githubusercontent.com/StanfordVL/iGibson/master/README.md)
- Maintenance: last release 2.2.2 on 2023-02-19; last push to the repository 2024-06-26.
  (sources: https://github.com/StanfordVL/iGibson/releases , https://api.github.com/repos/StanfordVL/iGibson)
- Install: the package index has a source archive only, which compiles a renderer with cmake
  (sources: https://pypi.org/pypi/igibson/json ,
  https://raw.githubusercontent.com/StanfordVL/iGibson/master/setup.py);
  the install guide requires `cmake`, `g++` and `libegl-dev`, shows Python 3.8 and Ubuntu 20.04, asks for an
  NVIDIA card with more than 6 GB, and needs a forked Bullet package (`pybullet-svl`).
  (source: https://stanfordvl.github.io/iGibson/installation.html)
- Licence: MIT for code. (source: https://api.github.com/repos/StanfordVL/iGibson)
- Verdict: on paper the best sensor match of the older tools (lidar plus depth in real scans), but unmaintained
  for nearly four years, written for Python 3.8, and its build needs EGL headers this machine does not have.
  Its authors moved to OmniGibson.

## 6. OmniGibson and BEHAVIOR-1K

- BEHAVIOR-1K is a benchmark of 1,000 household activities; OmniGibson is its simulator, built on NVIDIA
  Isaac Sim. (sources: https://raw.githubusercontent.com/StanfordVL/BEHAVIOR-1K/main/README.md ,
  https://behavior.stanford.edu/getting_started/installation.html)
- Maintenance: release v3.9.4 on 2026-10-30, commits on 2026-12-15. Code licence MIT.
  (sources: https://github.com/StanfordVL/BEHAVIOR-1K/releases , https://api.github.com/repos/StanfordVL/BEHAVIOR-1K)
- Scenes: 50 fully interactive scenes (houses, offices, hotels, shops, restaurants, schools) with more than
  9,000 object models. They are artist-built, not scans, and the models are encrypted for use only inside
  OmniGibson. (source: https://arxiv.org/abs/2403.09227)
- Sensors: a camera sensor and a `ScanSensor` described in the code as a "General 2D LiDAR range sensor and
  occupancy grid sensor", default 360 degrees at 1 degree per ray, range 0.05 to 10 m.
  (source: https://raw.githubusercontent.com/StanfordVL/BEHAVIOR-1K/main/OmniGibson/omnigibson/sensors/scan_sensor.py)
- Robots: wheeled bases (Turtlebot, Locobot, Husky, Freight), arms, and mobile manipulators (Fetch, Tiago,
  Stretch, R1). No legged robot. (source: https://behavior.stanford.edu/omnigibson/robots.html)
- Requirements stated by the project: Ubuntu 22.04 or newer, 32 GB memory, NVIDIA RTX 2070 or newer, 8 GB or
  more of video memory. Install is a setup script; conda is the default, with a flag to use the current Python
  environment; Docker is "temporarily unavailable"; the dataset licence is accepted by a flag.
  (source: https://behavior.stanford.edu/getting_started/installation.html)
- The setup script installs Isaac Sim 6.2.0 by pip and requires Python 3.12.
  (source: https://raw.githubusercontent.com/StanfordVL/BEHAVIOR-1K/main/setup.sh)
- Conflict to resolve before relying on it: NVIDIA's own requirements page for current Isaac Sim lists the
  minimum card as an RTX 4080 with 16 GB of video memory and a tested Linux driver of 595.58.03.
  (source: https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
  This workstation has 12 GB and driver 580, which cannot be upgraded without root.
- Verdict: the richest interactive homes and a real 2-D lidar model, but not real places, the heaviest
  runtime, and hardware below NVIDIA's documented minimum. Tick cost was not found.

## 7. AI2-THOR family: iTHOR, RoboTHOR, ProcTHOR, ArchitecTHOR

- A Unity-based simulator driven from Python. Install is `pip install ai2thor`; the first run downloads about
  500 MB. On Linux it needs an X server, or the `CloudRendering` platform for off-screen rendering.
  (source: https://ai2thor.allenai.org/ithor/documentation/)
- `CloudRendering` only requires the Vulkan loader library.
  (source: https://raw.githubusercontent.com/allenai/ai2thor/main/ai2thor/platform.py)
  That library and the NVIDIA Vulkan driver file are present on this workstation; not run.
- Actions are discrete by design. Defaults: move 0.25 m per step, rotate 90 degrees per step (configurable),
  snap to a grid; depth images and instance segmentation are off unless requested.
  (source: https://ai2thor.allenai.org/ithor/documentation/initialization/)
- Things respond: 125 object types with properties such as openable, pickupable, moveable, toggleable,
  breakable, sliceable, cookable, fillable. (source: https://ai2thor.allenai.org/ithor/documentation/objects/object-types/)
- How it models the real world: iTHOR is 120 hand-crafted rooms
  (source: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md);
  RoboTHOR is simulated apartments where "for each physical room, there is a corresponding synthetic
  equivalent" (source: https://ai2thor.allenai.org/robothor/); ProcTHOR houses are procedurally generated
  (source: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md). None are scans.
- Agents: a default agent, a LoCoBot, a drone and a manipulator arm; no legged body and no lidar.
  (sources: https://raw.githubusercontent.com/allenai/ai2thor/main/README.md ,
  https://ai2thor.allenai.org/ithor/documentation/initialization/)
- Maintenance: newest tag 6.0.0 (2024-04-05), newest package on the index 5.0.0 (2022-12-13), last commit
  2025-05-29. Licence Apache 2.0.
  (sources: https://github.com/allenai/ai2thor/releases , https://pypi.org/pypi/ai2thor/json ,
  https://github.com/allenai/ai2thor/commits.atom)
- Verdict: the closest stock match to "small discrete action alphabet in a home where things respond", and it
  probably installs here by pip. Against it: hand-modelled rooms, a separate Unity process rather than a
  library, dormant, and its makers have moved to MolmoSpaces. Reproducibility and tick cost were not found.

## 8. MolmoSpaces (the Allen Institute's successor line)

- "A Large-Scale Open Ecosystem for Robot Manipulation and Navigation" built on the MuJoCo physics engine,
  with the same assets also provided for Isaac and ManiSkill.
  (source: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md)
- Over 230,000 indoor environments and 130,000 object assets. (source: https://arxiv.org/abs/2602.11337)
  Scene families: 120 hand-crafted iTHOR rooms with many articulated assets, about 120,000 procedurally
  generated ProcTHOR houses, about 110,000 more using Objaverse objects, and about 110,000 generated by a
  language model. None are scans.
  (source: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md)
- Install: `uv pip install molmo-spaces==0.2.9`; Python 3.11 or newer; Linux and Mac.
  (sources: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md ,
  https://pypi.org/pypi/molmo-spaces/json)
- Maintenance: v0.2.9 on 2026-09-14, commits on 2026-12-11.
  (sources: https://github.com/allenai/molmospaces/releases , https://github.com/allenai/molmospaces/commits.atom)
- Robots in the code: Franka arm, mobile Franka, RB-Y1 mobile manipulator, floating grippers, and the Unitree
  G1 humanoid, which ships with bundled walking and balance policies.
  (sources: https://github.com/allenai/molmospaces/tree/main/molmo_spaces/robots ,
  https://raw.githubusercontent.com/allenai/molmospaces/main/README.md)
- Licence: code Apache 2.0; data CC BY 4.0 except Objaverse subsets under ODC-BY 1.0, some of whose objects
  are non-commercial. (source: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md)
- Verdict: the easiest fully interactive homes to install here (uv, no root, a library, actively maintained),
  on a physics engine that is a common route to real legged robots. It fails the author's stated preference:
  the homes are hand-made or generated, not real. Sensors, discrete navigation and tick cost were not checked.

## 9. ThreeDWorld (TDW)

- A Python controller that talks to a Unity "build", which "is a windowed application that requires a display
  and a GPU". (source: https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/install.md)
- On a headless Linux server: "TDW needs an active X server, which requires sudo to start", plus `sudo apt
  install` of Xorg and a generated `xorg.conf`. Inside Docker there is no graphics card access.
  (source: https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/server.md)
- Scenes are procedurally generated rooms or "pre-generated photorealistic scenes" streamed from a remote
  server; not scans.
  (source: https://raw.githubusercontent.com/threedworld-mit/tdw/master/Documentation/lessons/core_concepts/scenes.md)
- Maintenance: last release v1.13.0 and last commit on 2024-05-31. Licence BSD 2-clause.
  (sources: https://github.com/threedworld-mit/tdw/releases , https://api.github.com/repos/threedworld-mit/tdw)
- Verdict: BLOCKED on this workstation by the no-root rule, stale, and not real places. Reject.

## 10. SAPIEN and ManiSkill 3

- SAPIEN is a physics simulator and renderer with Python wheels; ManiSkill 3 is the robot-learning framework
  on top of it. (source: https://raw.githubusercontent.com/mani-skill/ManiSkill/main/README.md)
- Install: `pip install mani_skill torch`; rendering needs Vulkan.
  (source: https://maniskill.readthedocs.io/en/latest/user_guide/getting_started/installation.html)
  SAPIEN 3.0.3 (2026-03-10) has Linux wheels for Python 3.10 to 3.14 that need C library version 2.28 or
  newer; this machine has 2.39. (source: https://pypi.org/pypi/sapien/json)
- The Vulkan checklist in the install guide (the Vulkan loader, `nvidia_icd.json`, `10_nvidia.json`,
  `nvidia_layers.json`, `libGLX_nvidia`) is already satisfied on this workstation, so no root step is expected.
  Not run. (source: https://maniskill.readthedocs.io/en/latest/user_guide/getting_started/installation.html)
- Maintenance: ManiSkill v3.0.1 on 2026-04-21 (the first non-beta release), last commit 2026-08-02; the
  repository moved to the `mani-skill` organisation.
  (sources: https://github.com/mani-skill/ManiSkill/releases , https://github.com/mani-skill/ManiSkill/commits.atom)
- Scenes: ReplicaCAD, AI2-THOR (including ArchitecTHOR) and RoboCasa kitchens, each fetched by a download
  command. (source: https://maniskill.readthedocs.io/en/latest/user_guide/datasets/scenes.html)
  None are raw scans; ReplicaCAD is the artist recreation of one real apartment described above.
- Robots include the ANYmal C and Unitree Go2 quadrupeds, the Unitree H1 and G1 humanoids and the Fetch mobile
  manipulator. (source: https://maniskill.readthedocs.io/en/latest/robots/index.html)
- Sensors: "At the moment there is only the Camera sensor type"; a camera returns colour, depth in
  millimetres, 3-D position, segmentation, normals and albedo. No lidar.
  (source: https://maniskill.readthedocs.io/en/latest/user_guide/concepts/sensors.html)
  SAPIEN itself has "GPU-accelerated stereo depth sensor simulation" of active stereo depth cameras, the
  nearest model found to the robot's structured-light depth camera; no candidate models structured light as
  such. (source: https://raw.githubusercontent.com/haosulab/SAPIEN/master/readme.md)
- Speed: "RGBD + Segmentation data at 30,000+ FPS on a 4090 GPU" with many parallel environments.
  (source: https://raw.githubusercontent.com/mani-skill/ManiSkill/main/README.md)
- Reproducibility: seeding of random layout is documented as deterministic; the page does not say the physics
  is. (source: https://maniskill.readthedocs.io/en/latest/user_guide/concepts/rng.html)
  A 2026 preprint reports run-to-run variation in graphics-card-parallel physics for ManiSkill and Isaac Lab
  even with fixed seeds. (source: https://arxiv.org/abs/2607.13059)
  The single-environment processor-based physics mode is the one to test for byte-identical replays.
- Licence: code Apache 2.0, assets CC BY-NC 4.0.
  (source: https://raw.githubusercontent.com/mani-skill/ManiSkill/main/README.md)
- Verdict: the best-maintained pip-installable option that has both a responsive apartment and legged robot
  models. It does not offer scanned buildings out of the box, and it is manipulation-centred: there is no
  stock discrete navigation agent.

## 11. NVIDIA Isaac Sim and Isaac Lab with Matterport3D scans

- Isaac Sim is NVIDIA's ray-traced robot simulator; Isaac Lab is its robot-learning framework. Latest: Isaac
  Sim 6.2.0 (2026-10-14) and Isaac Lab 3.0.0 (2026-10-20). Both install by pip for Python 3.12.
  (sources: https://github.com/isaac-sim/IsaacSim/releases , https://github.com/isaac-sim/IsaacLab/releases ,
  https://pypi.org/pypi/isaacsim/json , https://pypi.org/pypi/isaaclab/json)
- Documented minimum hardware: GeForce RTX 4080 with 16 GB of video memory; Ubuntu 22.04 or 24.04; tested
  Linux driver 595.58.03; "GPUs with less than 16GB VRAM may be insufficient".
  (source: https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
  This workstation is below that on both memory and driver.
- Licence: source code Apache 2.0; the underlying Omniverse Kit and NVIDIA assets are under a separate NVIDIA
  licence. (source: https://docs.isaacsim.omniverse.nvidia.com/6.2.0/common/license-faq.html)
- Reproducibility: Isaac Lab documents identical results for rigid bodies on the same hardware and version,
  with variation across hardware.
  (source: https://isaac-sim.github.io/IsaacLab/main/source/features/reproducibility.html)
- Real scans with a legged robot exist as add-ons:
  - NaVILA-Bench runs Unitree Go2 quadruped and H1 humanoid robots through Matterport3D buildings with trained
    walking policies. It is pinned to Isaac Sim 4.1.0, Isaac Lab 1.1.0 and Python 3.10; last commit 2025-08-28.
    (sources: https://raw.githubusercontent.com/yang-zj1026/NaVILA-Bench/main/README.md ,
    https://github.com/yang-zj1026/NaVILA-Bench/commits.atom)
  - ViPlanner provides the Matterport3D import extension and was developed on the ANYmal quadruped; pinned to
    Isaac Sim 4.2.0 and Isaac Lab 1.2.0; last commit 2025-02-12.
    (sources: https://raw.githubusercontent.com/leggedrobotics/viplanner/main/omniverse/README.md ,
    https://github.com/leggedrobotics/viplanner/commits.atom)
- Verdict: the only route found where a robot with simulated legs walks inside a scan of a real building, and
  the strongest path to the physical robot. It is also the slowest and heaviest option, below hardware minimum
  here, and the scan add-ons are frozen on Isaac versions two major releases old. Keep it for the later
  hardware-transfer stage, not for the first experiments.

## 12. InternUtopia (formerly GRUtopia)

- An Isaac Sim based platform with a scene set called GRScenes ("100k interactive finely annotated scenes"),
  robot controllers for humanoids such as the Unitree G1, and social navigation benchmarks.
  (source: https://raw.githubusercontent.com/Sage-PhysicalAI/InternUtopia/main/README.md)
- Requires Isaac Sim 4.5.0, Ubuntu 20.04 or 22.04, Python 3.10; the scene set needs a signed user agreement;
  full assets are about 80 GB. (source: https://raw.githubusercontent.com/Sage-PhysicalAI/InternUtopia/main/README.md)
- Maintenance: last release 2.2.1 and last commit 2025-09; the repository moved organisations.
  (source: https://github.com/Sage-PhysicalAI/InternUtopia/releases)
- Verdict: not scans, Ubuntu 24.04 not listed, stale for over a year, gated assets. Reject for now.

## 13. Matterport3D Simulator (real photographs on a graph)

- The agent stands at real panorama capture points in the 90 Matterport3D buildings and sees the actual
  photographs: "All images and depth maps are real, not synthetic". Capture points are "on average 2.25m
  apart"; the agent can pan and tilt the camera and hop to a neighbouring point. About 1,000 frames per second
  on a 2017-era card. (source: https://raw.githubusercontent.com/peteanderson80/Matterport3DSimulator/master/README.md)
- Install is by Docker on an Ubuntu 18.04 image; needs the gated Matterport3D data.
  (source: https://raw.githubusercontent.com/peteanderson80/Matterport3DSimulator/master/README.md)
- Maintenance: only release v0.1 (2018); last code commit 2021-09-08.
  (sources: https://github.com/peteanderson80/Matterport3DSimulator/releases ,
  https://github.com/peteanderson80/Matterport3DSimulator/commits.atom)
- Verdict: the most literally real imagery of any candidate and discrete by nature, but motion is a 2 m jump
  between photo points, nothing moves, and it needs Docker. Reject; listed because it is the purest "real
  recording" simulator.

## Recommendation from this angle

1. For real places first: Habitat-Sim v0.3.4 with the Replica rooms or the three test scenes to prove the
   install and the replay gate, then HM3D once Matterport access is granted. Add change that is not
   self-motion with inserted rigid objects and Habitat 3.0 walking people. Accept that the tool is frozen.
2. For a world that responds, on the same simulator: ReplicaCAD (one real apartment, remodelled, with working
   doors and drawers) or the articulated HSSD homes. These are the nearest thing to "real and interactive".
3. If Habitat-Sim cannot be installed without root: ManiSkill 3 (pip, Vulkan files already present) with
   ReplicaCAD, or AI2-THOR in its Vulkan off-screen mode for ready-made discrete actions. Both give up scans.
4. Hold Isaac Sim with Matterport3D scans for the robot-transfer stage and re-check the hardware minimum then.

The trade the author has to make is plain: real scans give real appearance and layout but a dead world;
responsive worlds are modelled. Habitat-Sim is the one tool that can hold both kinds of scene behind one
interface.

## Not checked

- Whether Habitat-Sim actually installs on this workstation through micromamba, and whether its conda packages
  run against the system EGL library with driver 580. Nothing was installed.
- Whether any candidate gives byte-identical observations on repeated runs. No simulator was run.
- Whether a 360-degree range scan taken from one row of Habitat-Sim's equirectangular depth image matches the
  robot's lidar closely enough. This is an inference.
- How Habitat-Lab moves the Spot robot's base (teleported along the navigation mesh, or driven by physics).
- Whether Habitat-Sim's custom action registration still works as it did; only the three default actions were
  read from the source.
- The exact date the habitat-sim repository was archived: the archived flag comes from the GitHub interface;
  the date 26 Oct 2026 was read from the page banner by an automated page reader.
- How the 65 author-reconstructed Habitat-GS scenes were captured, and the licence and nature (captured or
  synthetic) of the InteriorGS scenes.
- Whether iGibson's 15 interactive scenes are modelled on real homes; its documentation was only read for
  installation.
- The BEHAVIOR dataset licence text, OmniGibson's tick cost, and whether OmniGibson really runs in 12 GB (the
  project says 8 GB is enough, NVIDIA says 16 GB minimum for the underlying Isaac Sim).
- AI2-THOR reproducibility, tick cost, the number of RoboTHOR apartments, and whether the Vulkan off-screen
  mode works with driver 580.
- MolmoSpaces sensors (depth, any range sensor), whether it offers a discrete navigation agent, and tick cost.
- Whether ManiSkill's processor-based physics mode is deterministic, and whether it ships a stock walking
  controller for the quadrupeds.
- Whether Xvfb (present on this machine) would let ThreeDWorld or AI2-THOR's default mode run with software
  rendering; the ThreeDWorld documentation does not mention it.
- Whether the Mini Pupper 2 or ROSpider URDF files load in any of these simulators. None was tried.
- Isaac Sim minimum requirements for the older 4.x versions that the Matterport3D add-ons are pinned to (that
  documentation page returned an error).
- GaussGym, a framework for training legged robots in Gaussian-splat scenes captured with a phone, was seen
  (https://github.com/escontra/gauss_gym, last commit 2025-10-30) but belongs with reconstruction pipelines
  and was not evaluated here.
- Two 2025-2026 papers surfaced by search and not read: Wanderland (https://arxiv.org/abs/2511.20620) and
  HumanoidVLN (https://arxiv.org/abs/2608.12860).
