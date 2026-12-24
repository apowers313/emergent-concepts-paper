# Fact-check of the candidate environments for egocentric perception (34 candidates, first of three groups)

Checked on 2026-12-15.

## What this file is

The five survey files in this folder (`10-real-scan-indoor-simulators.md`, `20-robot-physics-simulators.md`,
`30-real-place-reconstruction.md`, `40-recorded-egocentric-datasets.md`, `50-physical-robots.md`) make claims about
simulators, scene datasets, recorded datasets and robots that could host an experiment in which a learner sees the
world from a moving viewpoint. This file re-checks 34 of those candidates against primary sources: each project's
own repository, release notes, documentation, package index entry and dataset terms. The id in the first column is
the number the candidate carries in the merged candidate list (the survey files themselves do not print it).

How the check was done: public web pages and public metadata interfaces were read today. Nothing was installed,
downloaded or run, so every "runs on this machine" verdict is a reading of published requirements against the
machine, not a test. The machine is one workstation with Ubuntu 24.04.5, glibc 2.39, one NVIDIA GeForce RTX 4070
SUPER with 12 GB of video memory, NVIDIA driver 580.178.04, 902 GB of free disk, no root access, and no Docker,
Conda or ROS. Read from the machine today: `g++` 13.3.0 is present; the `cmake` command in `~/.local/bin` is a
broken launcher (it fails on start); the EGL development headers (`/usr/include/EGL`) are absent; `Xvfb` and
`xvfb-run` are present.

Verdict words: "holds" means every claim that could be checked was right; "holds-with-corrections" means the
overall picture is right but at least one stated fact was wrong or out of date; "unreliable" means the entry should
not be used without redoing it. No candidate in this group was unreliable.

## Corrections that could change a decision

1. Habitat-Sim (the simulator that renders scans of real buildings). Version 0.3.4 is only a git tag (2026-05-07).
   The newest published release, and the newest stable conda package, is 0.3.3. For Linux the stable conda channel
   has builds for Python 3.9 only, and the nightly channel has builds dated 2026-10-25 and 2026-10-26 for Python 3.10
   and 3.11 only. There is no Linux conda build for Python 3.12, although the README tells users to create a
   Python 3.12 environment. A no-root install therefore means either a user-space conda tool with the nightly
   channel on Python 3.10 or 3.11, or a source build.
2. Isaac Lab (NVIDIA's robot learning framework) no longer requires Isaac Sim (NVIDIA's ray-traced simulator
   application). Isaac Lab 3.0.0 installs the Newton physics engine by default, states "The standard installation
   runs without Isaac Sim", asks for driver 580.65.06 or newer on Linux (this machine has 580.178.04), and states
   "Isaac Sim's workstation memory requirements do not apply to a Newton-only installation". The 16 GB minimum
   applies only when the Isaac Sim extra is added.
3. The two research add-ons that load Matterport3D building scans into Isaac (NaVILA-Bench and ViPlanner) are
   pinned to Isaac Sim 4.1.0 and 4.2.0. The documented minimum of Isaac Sim 4.2 was a GeForce RTX 3070 with 8 GB of
   video memory, which this machine exceeds. Their real obstacles are different: Isaac Sim 4.x lists Ubuntu 20.04
   and 22.04 only, and the add-on code has not changed since 2025.
4. Mini Pupper 4 (the new small quadruped from MangDang). Its vendor simulation does include a simulated lidar,
   contrary to the survey: the Gazebo package has a launch argument `lidar` described as "Attach a simulated LD06
   and bridge /scan", and the MuJoCo package "publishes the joint states, IMU and LD06 scans". So the lidar model is
   the LD06, a 360-degree 2-D lidar. The vendor simulation is pinned to MuJoCo 3.7.0, not the current 4.1.0, and
   the ROS workspace is delivered as a Docker development container, which this machine cannot run.
5. Recorded datasets, sizes and contents that were unknown or wrong: MuSoHu is 1,044 GB (more than the free disk)
   and its licence is CC0 1.0; EgoPet is 250 GB, not small, and is gated; the public EgoLife release is video clips
   and captions only, with no gaze, inertial or head-pose files; JRDB is only 64 minutes long in total; the
   ARKitScenes object-detection subset alone is 623.4 GB and no inertial data is among its downloadable files.
6. Newton (the open-source physics engine from NVIDIA, Google DeepMind and Disney Research). Its own
   documentation says only run-to-run determinism on the same card, driver and build is tested, and that its
   collision stage rejects the across-cards mode. The survey said "run-to-run or across cards".

## Table

"Runs here without root" is a reading of published requirements, not a test. Longer explanations and all source
addresses are in the notes after the table.

| Id | Name | Overall | Runs here without root | What was checked | What was wrong (corrected fact, source) | Could not check |
|---|---|---|---|---|---|---|
| E1 | Habitat-Sim with Habitat-Lab | holds-with-corrections | yes with effort, untested: no Linux pip wheel; Linux conda builds exist for Python 3.9 (stable 0.3.3) and 3.10 or 3.11 (nightly of 2026-10-26); source build lacks EGL headers here | archive banner, releases, tags, pyproject.toml, README, build instructions, default actions, sensor types, both conda channel listings, PyPI, the determinism issue | v0.3.4 is a git tag, not a release; newest release and stable conda package is 0.3.3. No Linux conda build for Python 3.12. PyPI holds one file, a macOS-only development wheel from 2023. https://github.com/facebookresearch/habitat-sim/releases and https://api.anaconda.org/package/aihabitat/habitat-sim | whether any install route works here; byte-identical rendering; tick cost on this card |
| E4 | Gibson scans and original Gibson simulator | holds | data: only through a host simulator; original simulator: no (Docker, Python 3.5, Ubuntu 16.04) | data README, simulator README, releases, commit history | nothing wrong | text of the licence behind the web form; download size; scan quality compared with HM3D |
| E7 | HSSD (Habitat Synthetic Scenes Dataset) | holds-with-corrections | data only (15.6 GB); needs Habitat-Sim | Hugging Face card and metadata, project site | Hugging Face metadata reports the dataset as not gated today; last modified 2025-02-14, not 2024-05; size is 15.6 GB. https://huggingface.co/api/datasets/hssd/hssd-hab | how closely the designs follow specific real houses |
| E10 | iGibson 2.2 | holds-with-corrections | unknown, probably no: source-only package; EGL headers absent; written for Python 3.8 and Ubuntu 20.04 | README, installation page, setup.py, releases, PyPI, sensor and robot documentation, commit history | `g++` is present on this machine (the survey said absent). The lidar available to environments supports one beam only; the 16-beam lidar is a renderer example. https://stanfordvl.github.io/iGibson/environments.html | the "last push 2024-06" date; reproducibility; action alphabet |
| E13 | MolmoSpaces | holds | yes by requirements, untested: pip or uv, Python 3.11 or newer | README, PyPI, releases, commit history, paper abstract, robots folder | nothing wrong; the README scene table now adds up to about 340,000 scenes against "over 230k" in the paper. https://raw.githubusercontent.com/allenai/molmospaces/main/README.md | depth and range sensors; a discrete navigation agent; reproducibility; tick cost |
| E16 | Isaac Sim and Isaac Lab with Matterport3D scans | holds-with-corrections | Isaac Lab 3.0 with Newton: yes by requirements. Isaac Sim 6.2: below the 16 GB minimum. Scan add-ons: need Isaac Sim 4.1 or 4.2, which never listed Ubuntu 24.04 | Isaac Sim 6.2 requirements and pip pages, Isaac Lab 3.0 release notes, install and reproducibility pages, both add-on READMEs and commit histories, archived Isaac Sim 4.2 requirements, PyPI | "below documented minimum" is true only for Isaac Sim 6.2. Isaac Lab 3.0 runs without Isaac Sim. The scan add-ons use Isaac Sim 4.x, whose minimum was 8 GB. https://isaac-sim.github.io/IsaacLab/v3.0.0/source/isaaclab/installation.html | whether Isaac Sim 4.1 or 4.2 starts on Ubuntu 24.04 with driver 580; whether scans can be loaded on the Newton path |
| E19 | MuJoCo with MuJoCo Menagerie | holds | yes by requirements, untested: pip, Python 3.12, no video card needed | PyPI for three packages, changelog, releases, computation and overview documentation, Menagerie model list | nothing wrong | import of the two vendor robot description files; tick cost; reproducibility of rendered images |
| E22 | Newton physics engine | holds-with-corrections | yes by requirements, untested: pip, Python 3.11 or newer, driver R580 or newer | PyPI, releases, installation guide, sensors page, determinism page | determinism is run-to-run only, not across cards; licence is stated (Apache-2.0). https://newton-physics.github.io/newton/latest/concepts/determinism.html | tick cost; governance statement |
| E25 | Webots | holds | yes with effort: tarball installs without root; documented headless route is `xvfb-run`, which means software rendering of lidar and depth | releases, installation, system requirements, lidar, world settings, start options, robot folders, licence file | nothing wrong; three from-memory items confirmed (Apache 2.0; Spot and a hexapod are bundled; a conversion tool for robot description files exists) | rendering on the video card without a display; tick cost; byte-identical replays |
| E28 | Drake | holds | yes by its support table, untested: pip, Ubuntu 24.04, Python 3.12 | releases, installation table, PyPI, sensor list, parser documentation, licence file, framework documentation on randomness | nothing wrong; three from-memory items confirmed (BSD 3-clause; three parsers; deterministic by design) | actual run-to-run reproducibility; tick cost |
| E31 | Hiwonder ROSpider vendor simulation | holds | no as shipped: a VMware virtual machine image | the documentation chapter in full, the vendor's public repositories | nothing wrong | contents of the shared download folder; whether the robot description articulates the legs or carries sensor plug-ins; licence |
| E34 | MuJoCo Warp with Gaussian splat rendering | holds | yes by requirements, untested: pip, Python 3.11 or newer, NVIDIA card | documentation, PyPI, README, the determinism issue | nothing wrong | whether depth images include the splat; video memory need; byte-identical renders; the "low fidelity" wording |
| E37 | Isaac Sim neural reconstruction with 3DGRUT | holds-with-corrections | no by stated minimum (16 GB video memory) | Isaac Sim 6.2 requirements, the reconstruction page, 3DGRUT repository, sample dataset metadata, navigation tutorial | sample dataset storage is reported as 210 GB, not about 101 GB, and was last modified 2026-12-03; the driver number 595.58.03 is given as a tested version, not as a minimum. https://huggingface.co/api/datasets/nvidia/PhysicalAI-Robotics-NuRec | size of the current file tree (the card needs a login); whether simulated lidar sees splats; whether it starts on 12 GB |
| E40 | Polycam | holds-with-corrections | not applicable (phone application) | pricing page, GaussGym README | point-cloud formats including PLY appear as a Business plan feature (300 USD a year on sale, 400 list), not Basic. https://poly.cam/pricing | on-device versus cloud processing; which plan unlocks raw-data export |
| E43 | Matterport capture | holds | not applicable | reseller price page | nothing wrong | Matterport's own current prices |
| E46 | SplatSim | holds | not relevant (arm only) | repository page, README, commit history | nothing wrong | nothing material |
| E49 | Vid2Sim | holds | no (Unity application plus Conda) | repository page, README, commit history | nothing wrong | sensors beyond rendered views |
| E52 | HM3D (Habitat-Matterport 3D) | holds | data only; needs a host simulator | dataset page, Matterport access page, licence agreement, download list | nothing wrong; the access procedure the survey was unsure of is confirmed | how long approval takes; whether applicants without an academic institution are accepted |
| E55 | ARKitScenes | holds-with-corrections | data only; too large to take whole | README, data guide, licence, commit history | size is stated: 623.4 GB for one subset alone. No inertial data among the downloadable files. https://raw.githubusercontent.com/apple/ARKitScenes/main/DATA.md | size of the full raw set |
| E58 | World Labs Marble into Isaac Sim | holds | inherits the Isaac Sim 16 GB gap | the NVIDIA tutorial | nothing wrong | nothing material |
| E61 | HuRoN | holds | yes (file replay) | dataset page, catalogue entry of the cut-down copy | nothing wrong | whether velocity commands are in the recordings; full size |
| E64 | FrodoBots-2K | holds-with-corrections | yes for a subset (full set is 1 TB) | dataset card and metadata | the dataset now sits under a different owner name on Hugging Face (BitRobot); last modified 2025-09-23. https://huggingface.co/api/datasets/frodobots/FrodoBots-2K | form of the control values; whether the last 700 hours were ever added |
| E67 | MuSoHu | holds-with-corrections | data yes, but the whole set (1,044 GB) exceeds the 902 GB free | project page, data repository record | licence is stated: CC0 1.0. Size is 384 files, 1,044 GB. Latest version released 2023-09-19. https://doi.org/10.13021/ORC2020/HZI4LJ | sensor rates; whether the derived actions are stored or must be computed |
| E70 | NCLT | holds | yes; lidar and sensor files are small, images are about 100 GB a session | dataset page | nothing wrong | moving content; commands |
| E73 | JRDB | holds-with-corrections | not assessed; account needed | home page, dataset page | sensors and duration are stated: 64 minutes in total, 54 sequences, 360-degree colour plus lidar. https://jrdb.erc.monash.edu/dataset/ | odometry; download size |
| E76 | Aria Digital Twin | holds | yes: the reader installs from a ready wheel | dataset page, documentation, licence agreement, PyPI | nothing wrong; licence terms now read | download size |
| E79 | HOT3D | holds | not assessed | dataset page, licence agreement | nothing wrong | nothing material |
| E82 | Ego-Exo4D | holds | large; subsets by tool | documentation, getting-started page | nothing wrong | download size; licence text |
| E85 | EgoLife | holds-with-corrections | yes (512 GB of 902 GB free) | dataset card and file list, project page | the public release is confirmed to be video and captions only. https://huggingface.co/api/datasets/lmms-lab/EgoLife | whether sensor data can be had on request |
| E88 | SAYCam | holds | yes if access is granted | the paper, the repository's access rules | nothing wrong | download size |
| E91 | EgoPet | holds-with-corrections | yes, but 250 GB | project page, dataset metadata | not small: 250.6 GB, and gated behind a login. https://huggingface.co/api/datasets/amirbar1/egopet | nothing material |
| E94 | MangDang Mini Pupper 4 and 4+ | holds-with-corrections | simulation package: yes by requirements. ROS workspace: no as shipped (Docker container) | simulation repository README and install notes, ROS repository and four package READMEs, forum posts, store entry | a simulated lidar exists; the lidar is the LD06; the simulation is pinned to MuJoCo 3.7.0; the 299 USD offer was 10 units and closed on 2026-11-15. https://raw.githubusercontent.com/mangdangroboticsclub/mini-pupper-4-ros/main/src/mini_pupper_4_mujoco/README.md | the Kickstarter page (refused); the 339 USD tier; delivery date |
| E97 | Hiwonder JetHexa | holds | no (ROS 1 on Ubuntu 18.04) | store entry | nothing wrong | quality of its Gazebo model; ROS 1 availability on Ubuntu 24.04 |
| E100 | TurtleBot 4 and TurtleBot 4 Lite | holds | simulator: no by the documented route (apt needs root) | user manual, simulator page, forum thread | nothing wrong | current price (reseller page refused) |

## Notes for each candidate

### E1 Habitat-Sim with Habitat-Lab

Confirmed. The repository page carries the banner "This repository was archived by the owner on Oct 26, 2026. It is
now read-only." The README opens with "Beyond v0.3.4 this project is no longer receiving official active
development or maintenance by Meta internal teams." The default action set is exactly move_forward 0.25,
turn_left 10.0 and turn_right 10.0, and the default body is 1.5 high with radius 0.1 (`agent.py`). The sensor types
are colour, depth, semantic and audio, with an equirectangular sub-type; there is no lidar or inertial sensor
type. The README claims "several thousand frames per second" single-threaded and shows the sample line
"640 x 480, total time: 3.208 sec. FPS: 311.7". Robots load from the URDF robot description format (Fetch, Franka
and AlienGo are named). The maintainer reply on rendering reads "If you don't have a noise model enabled the random
seed doesn't influence rendering."

Corrected.

- The tags page lists v0.3.4 dated 2026-05-07, but the releases page marks v0.3.3 as "Latest", and
  `pyproject.toml` on the main branch still says `version = "0.3.3"`. There is no 0.3.4 release and no 0.3.4 conda
  package.
- Conda packages for Linux, read from the channel listings: the stable channel `aihabitat` has 0.3.3 in four
  builds, all for Python 3.9, uploaded 2025-01-27. The nightly channel `aihabitat-nightly` has versions
  0.3.3.2026.10.25 and 0.3.3.2026.10.26 with Linux builds for Python 3.10 and 3.11 (headless and physics
  variants). Neither channel has a Linux build for Python 3.12, yet the README says
  `conda create -n habitat python=3.12 cmake=3.27`.
- The Python package index does hold one `habitat-sim` file: `0.2.4.dev20230403`, a macOS-only wheel. For Linux the
  survey's "no pip wheel" is right.
- The source build is now `pip install . --no-build-isolation` (with `HABITAT_BUILD_GUI_VIEWERS=OFF` for a
  headless build). Its documented Linux prerequisites are installed with `sudo apt-get` (among them
  `libegl1-mesa-dev`), which is not possible here.
- Habitat-Lab, the task library, carries the same warning but its repository is not archived; its last commit is
  2026-05-07.

Sources: https://github.com/facebookresearch/habitat-sim , https://github.com/facebookresearch/habitat-sim/tags ,
https://github.com/facebookresearch/habitat-sim/releases ,
https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/pyproject.toml ,
https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/BUILD_FROM_SOURCE.md ,
https://api.anaconda.org/package/aihabitat/habitat-sim ,
https://api.anaconda.org/package/aihabitat-nightly/habitat-sim , https://pypi.org/pypi/habitat-sim/json ,
https://github.com/facebookresearch/habitat-sim/issues/1383

### E4 Gibson scans and the original Gibson simulator

Confirmed: 572 models and 1,440 floors; download through a web form that "will first take you to the license
agreement and then to the data"; the same form offers a copy prepared for Habitat-Sim; the simulator's last
release is 0.3.1 of 2018-08-11; it recommends Docker, Ubuntu 16.04, a card with more than 6 GB and Python 3.5. The
repository is not archived and had a commit on 2026-10-20.

Sources: https://raw.githubusercontent.com/StanfordVL/GibsonEnv/master/gibson/data/README.md ,
https://github.com/StanfordVL/GibsonEnv/releases

### E7 HSSD

Confirmed: 211 scenes, 18,656 object models, 202 articulated scenes of which 161 are public, licence CC BY-NC 4.0,
version 0.3.0 adds the articulated scenes. The card says the dataset "represents real interiors" and "more closely
mirrors real scenes than prior datasets"; that is the only support for the real-world link.

Corrected: the Hugging Face metadata returns `gated: false`, so no acknowledgement is enforced today even though
the card still carries the acknowledgement text; last modified 2025-02-14; storage 15.6 GB.

Sources: https://huggingface.co/datasets/hssd/hssd-hab/raw/main/README.md ,
https://huggingface.co/api/datasets/hssd/hssd-hab , https://3dlg-hcvc.github.io/hssd/

### E10 iGibson 2.2

Confirmed: last release 2.2.2 on 2023-02-19; the package index has a source archive only, so installing means
compiling; the requirements list a card with more than 6 GB, CMake, g++ and `libegl-dev`; the instructions use
Python 3.8 and a clean Ubuntu 20.04 with commands run as root. 15 interactive scenes and "hundreds of large 3D
scenes reconstructed from real homes and offices".

Corrected.

- `g++` is installed on this machine. What is missing is the EGL development package and a working `cmake` (CMake
  itself can be installed with pip, as the iGibson page notes).
- Lidar: the scan sensor that environments expose is a single-beam planar scan (default 240 degrees, 5.6 m), and
  the documentation states "Currently iGibson only supports n_vertical_beams == 1". The 16-beam Velodyne is a
  separate renderer example script.
- The last commit on the main branch is 2023-02-19.
- Bundled robots are Husky, TurtleBot, Freight, Fetch, JackRabbot, LocoBot and the MuJoCo Ant. There is no small
  legged robot.

Sources: https://stanfordvl.github.io/iGibson/installation.html , https://stanfordvl.github.io/iGibson/environments.html ,
https://stanfordvl.github.io/iGibson/renderer.html , https://stanfordvl.github.io/iGibson/robots.html ,
https://github.com/StanfordVL/iGibson/releases , https://pypi.org/pypi/igibson/json

### E13 MolmoSpaces

Confirmed: version 0.2.9 released 2026-09-14, last commit 2026-12-11, `pip install molmo-spaces==0.2.9` or the uv
equivalent, Python 3.11 or newer, code Apache 2.0, Objaverse parts under ODC-BY with some non-commercial objects
that can be filtered out, rendering device chosen with `MUJOCO_EGL_DEVICE_ID`. Scene families are hand-crafted
(120), procedurally generated (two families) and language-model generated; none are scans. Robots in the
repository: Franka, mobile Franka, RB-Y1, Unitree G1, two YAM arms and floating grippers. Data generation and
benchmarks are supported on MuJoCo only.

Sources: https://raw.githubusercontent.com/allenai/molmospaces/main/README.md , https://pypi.org/pypi/molmo-spaces/json ,
https://github.com/allenai/molmospaces/releases , https://arxiv.org/abs/2602.11337

### E16 Isaac Sim and Isaac Lab with Matterport3D scans

Confirmed: Isaac Sim 6.2.0 was released 2026-10-14 and Isaac Lab 3.0.0 on 2026-10-20. The Isaac Sim 6.2 table
gives a minimum of a GeForce RTX 4080 with 16 GB, Ubuntu 22.04 or 24.04, Python 3.12 by pip with glibc 2.35 or
newer. NaVILA-Bench names Isaac Sim 4.1.0, Isaac Lab 1.1.0 and Python 3.10, last commit 2025-08-28. ViPlanner names
Isaac Sim 4.2.0 and Isaac Lab 1.2.0, last commit 2025-02-12.

Corrected.

- The Isaac Sim page gives 595.58.03 as the driver it "was tested on", and its footnote on memory reads "GPUs with
  less than 16GB VRAM may be insufficient to run a complex scene rendering more than 16MP per frame." So 12 GB with
  driver 580 is untested and below the minimum, not excluded outright.
- Isaac Lab 3.0.0: "Isaac Lab installs Newton by default. The standard installation runs without Isaac Sim". Its
  requirements are Python 3.12, Ubuntu 22.04 or newer, a card of the RTX 20 series or newer, driver "580.65.06 or
  newer on Linux", and "Isaac Sim's workstation memory requirements do not apply to a Newton-only installation."
  It adds "Headless Newton simulation does not require RTX hardware."
- Isaac Sim 4.2 requirements (read from an Internet Archive copy, because NVIDIA's own page for that version now
  returns "not found"): minimum GeForce RTX 3070, 8 GB of video memory, Ubuntu 20.04 or 22.04, recommended Linux
  driver 535.129.03.
- Reproducibility: the Isaac Lab page adds that without its determinism setting "a tiled camera can render a few
  pixels differently from identical simulation state". That matters for byte-identical replays.

Sources: https://docs.isaacsim.omniverse.nvidia.com/6.2.0/installation/requirements.html ,
https://isaac-sim.github.io/IsaacLab/v3.0.0/source/isaaclab/installation.html ,
https://github.com/isaac-sim/IsaacLab/releases ,
https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/reproducibility.html ,
https://raw.githubusercontent.com/yang-zj1026/NaVILA-Bench/main/README.md ,
https://raw.githubusercontent.com/leggedrobotics/viplanner/main/omniverse/README.md ,
https://web.archive.org/web/2025id_/https://docs.isaacsim.omniverse.nvidia.com/4.2.0/installation/requirements.html

### E19 MuJoCo with MuJoCo Menagerie

Confirmed: 4.1.0 on 2026-12-01 and 4.0.0 on 2026-11-06; nine releases since August 2026; Python 3.10 support
removed in 4.0.0; licence Apache-2.0; "MuJoCo's simulation pipeline is entirely deterministic and reproducible",
with "Exact reproducibility is only guaranteed within a single version, on the same architecture"; models in the
URDF robot description format load; mesh collision uses the convex hull; rangefinder sensors can be attached to a
camera. Menagerie quadrupeds are Unitree A1, Go1 and Go2, ANYmal B and C, Google Barkour v0 and vB and Boston
Dynamics Spot; it has a RealSense D435i model and no Mini Pupper, no Hiwonder robot, no hexapod and no lidar.

Added.

- Since 4.0.0 the `mujoco` package is a small wrapper that installs `mujoco-core` (the engine, with ready Linux
  wheels for Python 3.11 to 3.14) and `mujoco-studio` (viewer and the Filament renderer). `mujoco-core` alone is
  enough for physics and rays.
- The colour change in 4.1.0 concerns the Filament renderer only.
- The Mini Pupper 4 vendor simulation pins `mujoco==3.7.0` and checks that `mujoco-core` is absent, so it cannot
  share an environment with MuJoCo 4.x (see E94).

Sources: https://pypi.org/pypi/mujoco/json , https://pypi.org/pypi/mujoco-core/json ,
https://mujoco.readthedocs.io/en/latest/changelog.html , https://mujoco.readthedocs.io/en/stable/computation/index.html ,
https://mujoco.readthedocs.io/en/stable/overview.html ,
https://raw.githubusercontent.com/google-deepmind/mujoco_menagerie/main/README.md

### E22 Newton physics engine

Confirmed: 1.9.0 on 2026-12-10, 1.8.0 on 2026-11-11, 1.7.0 on 2026-10-14; `pip install newton`; Python 3.11 minimum;
"Any GeForce RTX 20xx or newer"; driver "R580 or newer (CUDA 13)". The sensor list is inertial unit, contact, frame
transform, tactile (experimental) and camera (colour, depth, normals, albedo); no lidar sensor.

Corrected: the licence is Apache-2.0 (stated on the package index and the repository). On determinism the Newton
page says repeated runs "on the same GPU model, driver, and Warp build produce bitwise identical results", that
"Newton only tests RUN_TO_RUN", and that the collision stage "does not support GPU_TO_GPU". The solvers that
support it are XPBD, SemiImplicit, Featherstone, VBD and Steel; the MuJoCo solver is listed as "CPU; partial GPU".

Sources: https://pypi.org/pypi/newton/json , https://github.com/newton-physics/newton/releases ,
https://newton-physics.github.io/newton/latest/guide/installation.html ,
https://newton-physics.github.io/newton/latest/concepts/sensors.html ,
https://newton-physics.github.io/newton/latest/concepts/determinism.html

### E25 Webots

Confirmed: R2027a on 2026-12-03 with nightly builds up to 2026-12-14; "The tarball package can be installed without
the root privileges"; supported on Ubuntu 22.04, 24.04 and 26.04; the lidar "measures depth information (in meters)
from an OpenGL rendering"; licence Apache 2.0; the robot library includes Boston Dynamics Spot and the Mantis
hexapod; a conversion tool for URDF files exists (`urdf2webots`).

Added: the documented way to run without a screen is
`xvfb-run --auto-servernum webots --mode=fast --no-rendering --stdout --stderr --minimize --batch`. `xvfb-run` is
installed here, so Webots can probably start, but a virtual frame buffer draws in software, so lidar and depth
would not use the video card. For reproducibility the world settings have a `randomSeed` field (default 0), with
the note "Using a time-based seed makes simulations non-reproducible."

Sources: https://github.com/cyberbotics/webots/releases ,
https://raw.githubusercontent.com/cyberbotics/webots/master/docs/guide/installation-procedure.md ,
https://raw.githubusercontent.com/cyberbotics/webots/master/docs/guide/system-requirements.md ,
https://raw.githubusercontent.com/cyberbotics/webots/master/docs/reference/lidar.md ,
https://raw.githubusercontent.com/cyberbotics/webots/master/docs/reference/worldinfo.md ,
https://github.com/cyberbotics/webots/tree/master/projects/robots

### E28 Drake

Confirmed: v1.59.0 released on GitHub 2026-11-17 (its wheels reached the package index on 2026-12-11); pip is
supported on Ubuntu 24.04; wheels need Python 3.12 or newer; sensors are a colour-depth-label camera, an ideal
accelerometer and gyroscope and rotary encoders, with a noise model for range finders but no lidar class; parsers
for URDF, SDFormat and MuJoCo files; BSD 3-clause licence. On determinism the framework documentation requires
that every computation "must be a completely deterministic function. Any randomness must come in through a random
input port."

Sources: https://github.com/RobotLocomotion/drake/releases , https://drake.mit.edu/installation.html ,
https://pypi.org/pypi/drake/json , https://drake.mit.edu/doxygen_cxx/group__sensor__systems.html ,
https://drake.mit.edu/doxygen_cxx/group__stochastic__systems.html

### E31 Hiwonder ROSpider vendor simulation

Confirmed: the chapter installs a VMware virtual machine on a Windows host, imports a package archive
`simulations.zip`, plans the arm group with MoveIt2, and for Gazebo documents one command
(`ros2 launch robot_gazebo worlds.launch.py`) followed by mouse and toolbar instructions. No walking, velocity
command or sensor output is shown. The vendor's public repositories include SpiderPi-Pro and MiniHexa but no
ROSpider. The chapter's Gazebo links point to the Gazebo Classic repository, which suggests Gazebo Classic.

Source: https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/10_Movelt_%26_Gazebo_Simulation.html

### E34 MuJoCo Warp with Gaussian splat rendering

Confirmed: 4.1.0 on 2026-12-01; `pip install mujoco-warp`; Python 3.11 or newer; Apache-2.0; "requires an NVIDIA GPU
for fast simulation but supports CPU for development and debugging"; splat colour comes from "degree-0 spherical
harmonics"; "up to the first _MAX_SPLAT_HITS = 32 BVH intersections per ray"; simulated bodies occlude and are
occluded by splats; "By default, GPU execution in MJWarp is non-deterministic", with an option that turns
deterministic execution on; the tracking issue for that option was closed out in November 2026.

Sources: https://mujoco.readthedocs.io/en/latest/mjwarp/index.html , https://pypi.org/pypi/mujoco-warp/json ,
https://github.com/google-deepmind/mujoco_warp/issues/562

### E37 Isaac Sim neural reconstruction with 3DGRUT

Confirmed: reconstructions are stored as particle fields in the USD scene format and rendered with ordinary
geometry; the older custom file format "is going to be deprecated"; 3DGRUT is Apache-2.0 with a commit on
2026-12-14; the documentation says "Allow approximately five seconds for the viewport image to converge"; the
navigation tutorial uses a wheeled robot and points to a handbook that covers ROS 2 deployment.

Corrected: the sample dataset is gated (login and acceptance), licensed CC BY 4.0, last modified 2026-12-03, and
its storage is reported as 210 GB. That figure may include superseded file versions; the survey's 101 GB could not
be confirmed. The driver figure is a tested version, as in E16.

Sources: https://docs.isaacsim.omniverse.nvidia.com/6.2.0/assets/usd_assets_nurec.html ,
https://github.com/nv-tlabs/3dgrut , https://huggingface.co/api/datasets/nvidia/PhysicalAI-Robotics-NuRec

### E40 Polycam

Confirmed: the free plan exports glTF only; Basic is 150 USD a year or 30 USD a month; the GaussGym README says
"Exporting Raw Data may require the upgraded version of the app."

Corrected (medium confidence, because the page's comparison grid loses its tick marks when read as text): Basic is
described as "6 mesh export formats", and "Point cloud exports" (PLY, LAS and others) are listed as a Business
plan feature at 300 USD a year on sale, 400 list.

Sources: https://poly.cam/pricing , https://raw.githubusercontent.com/escontra/gauss_gym/main/README.md

### E43 Matterport capture

Confirmed as reseller prices: 100 USD for the mesh and point-cloud bundle, 150 USD for the E57 point cloud, per
model. Source: https://www.thefuture3d.com/services/matterpak

### E46 SplatSim and E49 Vid2Sim

Both confirmed. SplatSim: last commit 2025-09-04, Conda with compiled submodules, no licence shown. Vid2Sim: last
commit 2025-09-17, Unity environments driven through the ml-agents library, 30 environments built from 15-second
clips of 9 web videos, no licence shown.

Sources: https://github.com/qureshinomaan/SplatSim , https://github.com/Vid2Sim/Vid2Sim

### E52 HM3D

Confirmed: 1,000 scans, "free and available here for academic, non-commercial research". The access steps on
Matterport's page are: sign up for a free Matterport account, open Settings, then Developer Tools, and under the
dataset's name "select Request Access and complete the form"; downloads then use an access token generated in the
same place. The licence states "You agree to provide to Matterport Your name, email address and academic
institution". Download sizes: the training split is 32 GB (or 27 GB in the Habitat format), validation 4 GB.

Sources: https://matterport.com/habitat-matterport-3d-research-dataset ,
https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data ,
https://raw.githubusercontent.com/matterport/habitat-matterport-3dresearch/main/README.md

### E55 ARKitScenes

Confirmed: 5,047 captures of 1,661 scenes, a download script with no application step, a non-commercial licence,
last commit 2026-09-11.

Corrected: the data guide gives "623.4 GB for 5047 threedod scans" for the object-detection subset; the raw set is
larger and single captures can be fetched by id. The downloadable files are video, depth, confidence, camera
intrinsics, camera trajectory and meshes. No inertial file is listed, so self-motion is the camera trajectory only.

Sources: https://raw.githubusercontent.com/apple/ARKitScenes/main/README.md ,
https://raw.githubusercontent.com/apple/ARKitScenes/main/DATA.md

### E58 World Labs Marble into Isaac Sim

Confirmed: tutorial dated 2025-12-17; "exporting PLY and GLB files in World Labs Marble requires a paid plan". The
tutorial adds that sample files are offered free, which does not change the rejection.

Source: https://developer.nvidia.com/blog/simulate-robotic-environments-faster-with-nvidia-isaac-sim-and-world-labs-marble

### E61 HuRoN

Confirmed: 75 hours, 58 km, 24 days, 5 environments, over 4,000 interactions; spherical camera, 170-degree fisheye
camera, 2-D lidar (RPLiDAR S1), wheel odometry; "we publish low resolutional images due to privacy issues"; MIT
licence. The cut-down copy is 7.00 GiB with 120 by 160 images, and its "action" field is a 2-D position, not a
velocity command, so that copy does not settle whether commands were recorded.

Sources: https://sites.google.com/view/sacson-review/huron-dataset ,
https://www.tensorflow.org/datasets/catalog/berkeley_gnm_sac_son

### E64 FrodoBots-2K

Confirmed: about 2,000 hours, 1 TB, more than 10 cities, CC BY-SA 4.0, not gated, control inputs at 10 Hz with the
speed of each of 4 wheels, front camera 1024 by 576 and rear 540 by 360 at about 20 frames a second, position at
1 Hz, accelerometer at 100 Hz, gyroscope and magnetometer at 1 Hz.

Corrected: the dataset is now listed under the owner name BitRobot (the old address resolves to it) and was last
modified 2025-09-23. The note about 1,300 hours being ready is still the one dated 12 May 2024.

Sources: https://huggingface.co/datasets/frodobots/FrodoBots-2K/raw/main/README.md ,
https://huggingface.co/api/datasets/frodobots/FrodoBots-2K

### E67 MuSoHu

Confirmed: about 100 km, 20 hours, 300 trials, 13 people; the sensors are a Velodyne Puck 3-D lidar, a Stereolabs
ZED 2 stereo and depth camera with its inertial unit, a 360-degree camera and a microphone array; odometry and
actions come from a processing script.

Corrected: the data repository record states the licence CC0 1.0, lists 384 unrestricted files totalling 1,044 GB,
was first published 2023-02-24 and its latest version (6.0) was released 2023-09-19. Files can be fetched one at a
time.

Sources: https://people.cs.gmu.edu/~xiao/Research/MuSoHu/ , https://doi.org/10.13021/ORC2020/HZI4LJ

### E70 NCLT

Confirmed: 27 sessions over 15 months, 34.9 hours, 147.4 km, about 1.29 hours a session; Velodyne HDL-32E lidar,
Hokuyo planar lidars, omnidirectional camera rig, inertial unit, fibre-optic gyro, wheel odometry, GPS; pose ground
truth at roughly 100 Hz; Open Database License. Per session the image archive is about 100 GB while the planar
lidar and sensor archives are about 130 MB and 110 MB, so a lidar-and-odometry run needs little disk.

Source: https://robots.engin.umich.edu/nclt/

### E73 JRDB

Confirmed: 60,000 annotated frames, an account is required, CC BY-NC-SA 3.0, test annotations released
2025-09-14. The project is still active (new annotation sets announced 2026-05-06 and 2026-09-28).

Corrected: the dataset page states the content as "60,000 frames or 64 minutes of video (360 deg RGB + LIDAR point
cloud) from 54 sequences", indoor and outdoor. At about 71 seconds a sequence this is far too short for runs of
tens of thousands of ticks in one place.

Sources: https://jrdb.erc.monash.edu/ , https://jrdb.erc.monash.edu/dataset/

### E76 Aria Digital Twin

Confirmed: the dataset page says 200 sequences and about 400 minutes; 398 objects of which 74 move; two rooms
inside company offices; two grey cameras, one colour camera, two inertial streams and eye cameras. The
documentation says 236 sequences (and elsewhere 284 for the apartment and 52 for the office), so the count
discrepancy is real. The reader package 2.4.1 was uploaded 2026-12-03 with ready Linux wheels for Python 3.10 to
3.12 that need only glibc 2.17, so it installs here.

Licence terms, now read: last updated 2023-09-24; use is limited to "non-commercial research"; the download page
collects an email address and device information.

Sources: https://www.projectaria.com/datasets/adt/ ,
https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset ,
https://www.projectaria.com/datasets/adt/license/ , https://pypi.org/pypi/projectaria-tools/json

### E79 HOT3D

Confirmed: "Over 800 minutes of egocentric recordings", 33 objects, recordings under CC BY-SA and hand annotations
under CC BY-NC-SA, licence dated 2024-05-29.

Sources: https://www.projectaria.com/datasets/hot3d/ , https://projectaria.com/datasets/hot3D/license

### E82 Ego-Exo4D

Confirmed: version 2 has 1,286.30 video hours, 221.26 egocentric hours and 5,035 takes, in 131 scene contexts in 13
cities, takes of 1 to 42 minutes, with 7-channel audio, inertial data, eye gaze, two grey cameras and point
clouds. Access needs a licence agreement signed electronically; approval "typically takes around 48 hours" and the
download credentials "expire in 14 days".

Sources: https://docs.ego-exo4d-data.org/ , https://docs.ego-exo4d-data.org/getting-started/

### E85 EgoLife

Confirmed: 512 GB, MIT on the card, not gated, the card still reads "Data cleaning, stay tuned!", last modified
2025-03-13.

Corrected: the file list holds 32,001 video files, 808 caption files and two question-answer files, in one folder
per resident. There are no gaze, inertial, head-pose or raw glasses recordings. The doubt in the survey is settled:
the public release is video and captions only. The speech is tagged as Chinese.

Sources: https://huggingface.co/api/datasets/lmms-lab/EgoLife , https://egolife-ai.github.io/

### E88 SAYCam

Confirmed: three children, about 2 hours a week from about 6 to 32 months; "over 1,800 videos with more than 460
unique recording sessions, yielding well over 500 hr of footage" (the introduction of the same paper says "more
than 415 hours"); lens widened to 109 by 70 degrees; 480 lines at up to 30 frames a second. The repository's rules
answer "Can individuals not associated with an institution be authorized?" with "No."

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/ ,
https://databrary.github.io/guide/more-information/faq.html

### E91 EgoPet

Confirmed: 6,646 segments from 819 videos (482 from TikTok, 338 from YouTube), about 84 hours, mean 45.55 seconds;
motion paths are estimated from the video; no licence is stated.

Corrected: the dataset is 250.6 GB and gated behind a login, last modified 2024-08-16.

Sources: https://www.amirbar.net/egopet/ , https://huggingface.co/api/datasets/amirbar1/egopet

### E94 MangDang Mini Pupper 4 and 4+

Confirmed: the simulation repository lists three variants, Mini Pupper 4 (413.4 g, ESP32), Mini Pupper 4+ (630.5 g,
Raspberry Pi 5 plus ESP32) and Mini Pupper 4Q (424 g, Arduino UNO Q); it asks for uv, Python 3.12 and for the
video-card mode "an NVIDIA GPU and driver 580 or newer"; a processor-only mode runs on plain MuJoCo; licence
Apache-2.0; the camera of the 4Q is "not part of the model". The ROS repository targets ROS 2 Jazzy and offers both
a learned walker and the Stanford gait. Seven vendor repositories were updated between 2026-12-09 and 2026-12-14.
The Kickstarter launch on 2026-12-15 is stated in the announcement of the vendor joining the Open Source Robotics
Alliance.

Corrected.

- A simulated lidar exists. Gazebo package: launch argument `lidar`, default false, "Attach a simulated LD06 and
  bridge /scan", plus a documented headless run. MuJoCo package: "The simulator stands in for the robot: it
  publishes the joint states, IMU and LD06 scans that the robot's drivers publish", with a `lidar_min` range
  setting and a noise `seed`. So the lidar on the 4+ is the LD06.
- The worlds are hand-built mazes, stairs and wall layouts, not real places.
- Pins: `mujoco==3.7.0` and MuJoCo Warp 3.7.0.1 with a vendor patch; the installer checks that `mujoco-core` is not
  installed.
- The ROS workspace is meant to run in a supplied Docker development container, and its MuJoCo package is a ROS
  node paced by a `real_time_factor` setting, not a function stepped from Python. Docker and ROS are not available
  on this machine. The simulation package alone (robot body, servo model, inertial sensor) does install with uv.
- Store entry: "Mini Pupper 4 Pioneer Program", 299 USD delivered, "LIMITED TO 10 UNITS ONLY", order window
  30 October to 15 November 2026, with the note "Kickstarter Price: ~$399 USD".

Sources: https://raw.githubusercontent.com/mangdangroboticsclub/mini-pupper-4-sim/main/README.md ,
https://raw.githubusercontent.com/mangdangroboticsclub/mini-pupper-4-sim/main/docs/INSTALL.md ,
https://github.com/mangdangroboticsclub/mini-pupper-4-ros ,
https://raw.githubusercontent.com/mangdangroboticsclub/mini-pupper-4-ros/main/src/mini_pupper_4_mujoco/README.md ,
https://raw.githubusercontent.com/mangdangroboticsclub/mini-pupper-4-ros/main/src/mini_pupper_4_gazebo/README.md ,
https://discourse.openrobotics.org/t/mang-dang-creators-of-the-mini-pupper-joins-the-osra-a-mini-pupper-4-giveaway/60843 ,
https://mangdang.store/products/mini-pupper-4.json

### E97 Hiwonder JetHexa

Confirmed from the store entry (updated 2026-12-15): four kits from 674.99 to 1,087.99 USD; "Ubuntu 18.04 LTS + ROS
Melodic"; EAI G4 or SLAMTEC C1 lidar; Astra Pro Plus depth camera; HX-35H bus servos; 11.1 V 3500 mAh battery,
60 minutes; "Provide an accurate URDF model"; "integrates with Gazebo simulation".

Source: https://www.hiwonder.com/products/jethexa.json

### E100 TurtleBot 4 and TurtleBot 4 Lite

Confirmed: RPLIDAR A1M8 lidar; OAK-D-Pro camera (OAK-D-Lite on the Lite); 0.31 m/s in safe mode and 0.46 m/s
without; the simulator is installed with `sudo apt install ros-jazzy-turtlebot4-simulator` on Ubuntu 24.04 and
needs Gazebo Harmonic, also from apt; simulator worlds are depot, maze and warehouse, all hand-built. The forum
thread records the base maker's bankruptcy and the statement that the robot is expected "to be available into
late 2026", with a successor "in the planning stages".

Sources: https://turtlebot.github.io/turtlebot4-user-manual/overview/features.html ,
https://turtlebot.github.io/turtlebot4-user-manual/software/turtlebot4_simulator.html ,
https://discourse.openrobotics.org/t/turtlebot-4-and-irobot/51455

## What stayed unchecked across the group

- Nothing was installed or run. Every install verdict, every tick cost and every byte-identical-replay claim is
  still untested on this machine.
- GitHub's metadata interface refused requests all session (rate limit), so "last push" dates were replaced by the
  date of the last commit on each default branch. The iGibson "last push 2024-06" claim was not confirmed; its last
  commit on the main branch is 2023-02-19.
- Three pages refused automated reading: the Mini Pupper 4 Kickstarter page, the TurtleBot 4 reseller page, and
  NVIDIA's own Isaac Sim 4.x requirement pages (an Internet Archive copy was used for the last).
- The Hiwonder shared download folder was not opened, so what the ROSpider robot description contains is unknown.
