# NVIDIA Isaac family as a 3-D environment for this project: fact check

Date of research: 2026-12-19. Every claim below was read from a live page on that
date; the URL follows the claim. "search summary" means only a search-result
snippet was seen, not the page itself. "not verified" means no source was found.
Release dates on GitHub release pages show day and month only; the year is
inferred from the order of releases and from dated forum posts.

This note reports facts. It does not recommend for or against.

## 1. What the family consists of today

- Isaac Sim: the full simulator built on the Omniverse Kit SDK (PhysX physics,
  RTX rendering, GUI). Newest release is 6.3.0, marked "Latest" and dated
  18 Dec (2026) -- one day before this research.
  https://github.com/isaac-sim/IsaacSim/releases
- Isaac Lab: the Python robot-learning framework. Newest release is v3.0.0,
  dated 20 Oct (2026), marked "Latest". The GitHub README heading already reads
  "Isaac Lab 3.1.0" and a release/3.1.0 docs branch exists, but no 3.1.0 release
  was found. https://github.com/isaac-sim/IsaacLab/releases ,
  https://github.com/isaac-sim/IsaacLab ,
  https://isaac-sim.github.io/IsaacLab/release/3.1.0/source/refs/release_notes.html
- Newton: a separate open-source physics engine (Linux Foundation project,
  started by Disney Research, Google DeepMind and NVIDIA). Newest release is
  v1.9.0, dated 10 Dec (2026). https://github.com/newton-physics/newton ,
  https://github.com/newton-physics/newton/releases
- OV PhysX and OV RTX ("OVRTX"): the PhysX engine and the RTX renderer packaged
  as standalone libraries that Isaac Lab can use without Isaac Sim.
  https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0

The largest change of 2026: Isaac Lab 3.0 no longer requires Isaac Sim. The
installation page says "the standard installation runs without Isaac Sim" and
installs Newton by default. Isaac Sim is still needed for Isaac Sim PhysX or
RTX, the ROS bridge, XR teleoperation, livestreaming and Kit tooling.
https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html ,
https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0

## 2. Versions, dates, and how fast things move

Isaac Sim releases (GitHub; year inferred):
- v5.0.0 GA 08 Aug (2025), v5.1.0 GA 21 Oct (2025)
- v6.0.0-dev 19 Dec (2025), v6.0.0-dev2 16 Mar (2026)
- v6.0.0 GA 04 Jun (2026), v6.0.1 22 Jun, v6.1.0 GA 10 Sep,
  v7.0.0a1 (alpha, pre-release) 18 Sep, v6.2.0 GA 14 Oct, v6.3.0 GA 18 Dec
https://github.com/isaac-sim/IsaacSim/releases
- The 6.2 GA forum announcement is dated October 22, 2026 and calls 6.2 mainly a
  bug-fix release to support Isaac Lab 3.0 GA.
  https://forums.developer.nvidia.com/t/isaac-sim-6-2-general-availability/386512

Isaac Sim 6.3.0 contents: Kit SDK 110.4.2, Ubuntu 26.04 support added,
Ubuntu 22.04 support ended, Newton updated to 1.9, ROS 2 Humble backend
removed, ROS 2 Lyrical added, the old asset browsers removed, the
`isaacsim-common` wheel no longer installed.
https://docs.isaacsim.omniverse.nvidia.com/latest/overview/release_notes.html

Isaac Lab releases (GitHub; year inferred):
- v2.3.0 28 Oct (2025), v2.3.1 04 Dec (2025), v2.3.2 02 Feb (2026, last release
  from the old main branch)
- v3.0.0-beta 17 Mar (2026), v3.0.0-beta2 17 Jun, v3.0.0-beta2.patch1 02 Jul,
  v3.0.0-EA 16 Sep, v3.0.0 GA 20 Oct
https://github.com/isaac-sim/IsaacLab/releases
- v3.0.0 pins: Isaac Sim 6.2, Newton 1.6.1, Python 3.12, PyTorch 2.11 with
  CUDA 13.0, Warp 1.17. https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0
- Note the mismatch: Isaac Lab 3.0.0 targets Isaac Sim 6.2 and Newton 1.6.1,
  while Isaac Sim is now 6.3 with Newton 1.9. Whether Isaac Lab 3.0.0 works
  with Isaac Sim 6.3: not verified.

Newton releases (GitHub; years per changelog links): v1.6.0 10 Sep 2026,
v1.6.1 05 Oct, v1.7.0 14 Oct, v1.8.0 11 Nov, v1.9.0 10 Dec -- roughly one
feature release a month. https://github.com/newton-physics/newton/releases

Activity indicators:
- Isaac Lab repo: 8.9k stars, 78 open issues, 186 open pull requests,
  4,436 commits. https://github.com/isaac-sim/IsaacLab
- Newton repo: 6.2k stars, 858 forks; Issues tab shows 330 and Pull requests
  213 (page does not say open vs total). https://github.com/newton-physics/newton

Breaking changes in Isaac Lab 3.0 that show the churn rate: quaternion order
changed from (w,x,y,z) to (x,y,z,w); sensor and asset data now return
`ProxyArray` (must use `.torch` or `.warp`); the old IMU became `PVA`;
`AppLauncher` reduced to compatibility; `isaaclab.sh` removed; uv is the only
supported install method; `--headless` no longer disables visualizers.
https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0 ,
https://docs.nvidia.com/isaaclab/isaac-lab/migrating-to-3-0 (search summary)

## 3. Does it run on this machine?

Machine: Ubuntu 24.04, one GeForce RTX 4070 SUPER (12 GB), NVIDIA driver 580,
Python 3.10-3.12 with uv, no root, no Docker, no Conda, no ROS.

### 3a. Full Isaac Sim 6.3

Published requirements (minimum column):
- OS: Ubuntu 24.04/26.04 or Windows 11 -- MET.
- GPU: GeForce RTX 4080; VRAM 16 GB -- NOT MET (4070 SUPER, 12 GB).
- RAM 32 GB, 50 GB SSD -- met per the machine description (90+ GB RAM).
- Linux driver: "Isaac Sim was tested on these driver versions": 595.58.03 --
  the machine has the 580 branch, so the tested version is NOT MET, and the
  driver cannot be changed without root.
https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html

Nuances the docs state:
- "GPUs with less than 16GB VRAM may be insufficient to run a complex scene
  rendering more than 16MP per frame." and "Due to VRAM constraints, some
  tutorials and benchmarks may not run on GPU below the minimum
  specifications." The page does not say a 12 GB card is unsupported outright.
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html
- The Omniverse Kit technical-requirements page lists three validated Linux
  driver branches: R620 620.70.06, R595 595.58.03, R580 580.95.05, and gives
  GeForce RTX 3070 as the Kit minimum GPU. So an R580 driver at 580.95.05 or
  later is validated for Kit generally, though the Isaac Sim page names only
  595.58.03. The machine's exact 580.x sub-version was not given.
  https://docs.omniverse.nvidia.com/dsx/latest/common/technical-requirements.html
- A lightweight "Isaac Sim Compatibility Checker" app exists to test a machine.
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html

Install method:
- pip install exists: `pip install isaacsim[all,extscache]==6.3.0.0
  --extra-index-url https://pypi.nvidia.com`. Requires Python 3.12 exactly and
  GLIBC 2.35+. A venv is recommended; venv and Conda are shown, uv is not
  mentioned. No root step is listed for a venv install. The EULA is accepted by
  a prompt or `OMNI_KIT_ACCEPT_EULA=YES`.
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_python.html
- Whether Ubuntu 24.04's GLIBC is 2.35 or newer: not verified from a source in
  this pass (check with `ldd --version`).
- Internet access is needed for the default online asset root.
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html

### 3b. Isaac Lab 3.0 without Isaac Sim (Newton default)

- Python 3.12, managed by uv -- MET. uv is the recommended and only supported
  method: clone the repo and `uv run isaaclab ...`; or install the `isaaclab`
  wheel from NVIDIA's index with uv.
  https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html
- OS: "Ubuntu 22.04+ on x86_64" -- MET.
- GPU: "The default CUDA 13 stack requires Turing or newer" -- MET.
- VRAM: no fixed figure. "RAM and VRAM needs depend on the task, number of
  parallel environments, and camera workload." Isaac Sim's workstation memory
  requirements are stated not to apply to Newton-only installs.
- Driver: the table lists "595.58.03 on Linux x86_64" and a hint says "The
  default environment also installs PyTorch with CUDA 13.0, which sets the
  driver minimum above" and "Warp 1.17's CUDA 12 wheels alone can run with
  older drivers; meeting only Warp's minimum is not enough for the default GPU
  training environment." -- by the letter of this page, driver 580 is NOT MET.
  https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html
- Root: not needed on x86_64 for the standard install per the page; apt
  packages are listed only for DGX Spark/aarch64 and for the `mimic` extra
  (`sudo apt install cmake build-essential`).
  https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html
- "Headless Newton simulation does not require RTX hardware." Cameras add the
  chosen renderer's requirements; "RTX rendering has its own GPU and driver
  requirements". https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html

### 3c. Newton alone

- Requirements: Python 3.11+, Linux x86-64, "NVIDIA Turing or newer, driver
  R580 or newer (CUDA 13)". Install: `pip install "newton[examples]"`. Runs on
  CPU too (`--device cpu`). -- ALL MET, including the driver.
  https://github.com/newton-physics/newton

### 3d. Summary of fit

- Newton alone: published requirements met.
- Isaac Lab 3.0 kit-less: OS, Python, uv, GPU generation met; listed driver
  (595.58.03) not met; VRAM unspecified.
- Isaac Sim 6.3: OS and pip install met; VRAM minimum (16 GB) not met; tested
  driver (595.58.03) not met, although R580 580.95.05 is a validated Kit
  driver branch.
- Whether Isaac Lab 3.0 or Isaac Sim 6.3 actually start on driver 580 with a
  12 GB card: not verified (nothing was installed or run).

### 3e. Cloud and rented options

- Isaac Sim docs list: Isaac Launchable, NVIDIA Brev, AWS, Azure, Google Cloud,
  Tencent Cloud, Alibaba Cloud, Volcano Engine, Baidu Cloud, and a remote
  workstation. Isaac Automator automates deployment to AWS, Azure, GCP and
  Alibaba. No instance types or prices on that page.
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_cloud.html
- Isaac Lab docs also name Isaac Automator and Docker images
  (`nvcr.io/nvidia/isaac-lab:3.0.0` and `:3.0.0-kitless`).
  https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html
- Rough prices (all search summary, not read on the provider's own page):
  - AWS g6e.xlarge (one L40S, 48 GB): about $1.86/hour on demand in us-east-1.
    https://instances.vantage.sh/aws/ec2/g6e.xlarge
  - NVIDIA Brev estimates: T4 $0.40/hour (GCP) or $0.53 (AWS); A10G $1.01/hour
    (AWS). https://www.nvidia.com/en-us/launchables/pricing
  - L40S elsewhere: about $0.92 to $0.99/hour (Hostinger tracker, RunPod, as of
    September 2026). https://www.hostinger.com/tutorials/cloud-gpu-pricing/ ,
    https://www.runpod.io/gpu-cloud/pricing
  - Note: the Isaac Sim requirements page says "GPUs without RT Cores (A100,
    H100) are not supported."
    https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html

## 4. The nine needs

### Need 1: egocentric sensor stream (color, depth, 2-D lidar, self-motion)

- Camera (Isaac Lab `Camera`): outputs include rgb/rgba, rgb_hdr, depth
  (`distance_to_image_plane`), `distance_to_camera`, normals, albedo,
  motion_vectors, semantic and instance segmentation. Tiled-camera support was
  folded into `Camera`.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/camera.html
- Three renderer choices:
  - Newton Warp (kit-less, rasterization/lightweight ray tracing): lowest VRAM
    and "high camera throughput"; no motion vectors and no "full RTX material
    transport"; textures via `enable_textures=True`.
  - OVRTX (kit-less RTX, path tracing available): "higher visual fidelity",
    "uses more VRAM than Newton Warp".
  - Isaac RTX (needs Isaac Sim): broad RTX and Replicator output set; the docs
    advise against it as the default performance path for new work.
  https://docs.nvidia.com/isaaclab/isaac-lab/select-and-configure-a-renderer.md
- The camera page says Newton Warp/OptiX support rgb, depth, normals, albedo
  and segmentation but not motion vectors. A different docs page (search
  summary) says Newton Warp and ovrtx "support only rgb and depth". The two
  pages disagree; which is current: not verified.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/camera.html
- Lidar, two routes:
  - Ray Caster: reports the first hit along each ray of a pattern;
    `patterns.LidarPatternCfg` takes channels, vertical and horizontal field of
    view, and horizontal resolution. A single-channel (2-D) setting is not
    described explicitly on the page (not verified, but the channel count is a
    parameter). On Newton it "queries the live scene BVH and therefore sees
    every collision shape" including moving bodies; on PhysX the single-mesh
    version needs static meshes and `MultiMeshRayCaster` is needed for moving
    ones. https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/ray_caster.html
  - OvRTX LiDAR: rotary and solid-state scans as point clouds with intensity
    and validity; the Cartpole lidar tasks are called experimental.
    https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/lidar.html
- Self-motion: IMU sensor (angular velocity and proper linear acceleration),
  joint state, contact sensor, frame transformer.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/index.html
- A free-floating camera with no robot: not found as a documented ready-made
  task (not verified); cameras attach to a prim with an offset.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/camera.html
- Pain point: "A read taken between a reset and the next step returns the
  previous frame" for RTX-based sensors, with no direct workaround; first
  frames may be blank until textures load (docs suggest about 12
  `sim.step_visualization()` calls).
  https://isaac-sim.github.io/IsaacLab/main/source/refs/issues.html

### Need 2: small discrete action set, one tick per Python call

- Isaac Lab environments inherit `gymnasium.Env`; `step(action)` takes a tensor
  of shape `(num_envs, action_dim)` and returns observations, rewards,
  terminated, truncated, extras. `decimation` sets physics steps per call.
  https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.envs.html
- Discrete action spaces: not stated in the part of the API page read. The
  shipped legged tasks use continuous joint targets or velocity commands
  (inferred from task names such as velocity tracking; not verified in detail).
  A discrete set (forward, turn left, turn right...) would be a thin wrapper
  the project writes on top of a walking policy or a velocity command; whether
  such a wrapper ships ready-made: not verified.
- Running with one environment (`num_envs=1`): not stated on the page read.
- Full Isaac Sim can also be driven from a standalone script:
  `SimulationApp({"headless": True})` then `simulation_app.update()` to advance
  one frame.
  https://docs.isaacsim.omniverse.nvidia.com/latest/python_scripting/manual_standalone_python.html
- Consequence for a legged robot: one learner "tick" (for example "step
  forward one cell") is many physics steps plus a locomotion controller, not a
  single state change. This follows from the decimation and policy structure
  above; no doc states it for this project's use.

### Need 3: exact repeatability -- what the docs promise

Physics:
- Same hardware and same Isaac Sim/PhysX version: "the simulation produces
  identical results for scenes with rigid bodies and articulations."
- Across hardware: results "can vary across different hardware configurations
  due to floating point precision and rounding errors."
- "PhysX does not guarantee determinism for any scene with non-rigid bodies,
  such as cloth or soft bodies."
- Newton has `deterministic_mode`: `"run_to_run"` (reproducible on one GPU) or
  `"gpu_to_gpu"` (across GPU architectures). XPBD and Featherstone solvers
  support both; MJWarp on GPU and Steel support only run_to_run (MJWarp with
  sensors disabled). MuJoCo on CPU "is already reproducible".
- Cost: "Deterministic execution can increase memory use and reduce simulation
  performance."
- PhysX/OvPhysX enhanced determinism is "best-effort on OvPhysX and not
  verified end to end."
- Changing simulation parameters at run time (for example randomizing physics
  materials) can change execution order and make runs diverge; the docs advise
  doing it only at setup.
https://isaac-sim.github.io/IsaacLab/main/source/how-to/reproducibility.html

Rendered images:
- Newton rendering "needs Warp's global determinism mode"; without it "a tiled
  camera can render a few pixels differently from identical simulation state."
  Scripts outside the RL entry points must set `warp.config.deterministic`
  themselves before creating the environment.
- The `--deterministic` flag also sets strict PyTorch determinism.
- No determinism promise for RTX / OVRTX path-traced images was found on this
  page (not verified). Related known issues: denoiser speckles, DLSS artifacts
  at low resolution, materials loading late (docs suggest `rt_subframes` >= 2),
  blank first frames, cold-cache near-black Gaussian scenes.
https://isaac-sim.github.io/IsaacLab/main/source/how-to/reproducibility.html ,
https://docs.isaacsim.omniverse.nvidia.com/latest/overview/known_issues.html ,
https://isaac-sim.github.io/IsaacLab/main/source/refs/issues.html

Open counter-evidence:
- Isaac Lab issue #3824 (open since Oct 24, 2025): with fixed seed and zero
  actions, CPU PhysX results depend on which environment index an object is in.
  A maintainer re-ran it on Sep 22, 2026 with Isaac Sim 6.2: still present,
  position error up to 0.585 m, and up to 0.120 m even with
  `PhysxCfg(deterministic=True)`. The reporter saw no discrepancy on GPU.
  https://github.com/isaac-sim/IsaacLab/issues/3824

### Need 4: rich worlds -- indoor buildings and outdoor nature

Shipped with Isaac Sim (12 environments): three grid rooms, four warehouses,
a simple room, a hospital floor, a multi-room office, a JetRacer track, and a
small-warehouse digital twin. None is outdoor or has vegetation or natural
terrain. https://docs.isaacsim.omniverse.nvidia.com/latest/assets/usd_assets_environments.html

Scans or reconstructions of real places:
- NuRec (NVIDIA's Gaussian-splat / neural reconstruction stack) loads
  reconstructed real scenes into Isaac Sim as USDZ. https://docs.nvidia.com/nurec/index.html
- Ready-made dataset: nvidia/PhysicalAI-Robotics-NuRec on Hugging Face, 13
  scenes (cafe, living room, office lounge, office floor, lab-like spaces),
  about 101 GB, license CC-BY-4.0, main branch targets Isaac Sim 6.1, gated
  behind accepting conditions. Only some scenes include a mesh (which is what
  gives collision geometry) and an occupancy map. Known artifacts: white
  speckles during fast motion and dark patches from an RTX sorting issue.
  https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-NuRec
- Gaussian visuals have no collision by themselves; tutorials add a ground
  plane or collider mesh (search summary).
  https://developer.nvidia.com/blog/simulate-robotic-environments-faster-with-nvidia-isaac-sim-and-world-labs-marble
- Gaussian scenes need the RTX path (Isaac Sim or OVRTX). With multiple
  environments "environments are rendered one after another, which can
  substantially slow down rendering."
  https://docs.nvidia.com/isaaclab/isaac-lab/select-and-configure-a-renderer.md
- Third-party sources listed in the Isaac Sim docs: Lightwheel SimReady Store
  ("Open-source and commercial environment and prop assets"), SpatialVerse
  (InteriorAgent, InteriorGS indoor datasets), XGRIDS scan-to-simulation,
  MolmoSpaces (articulated objects and indoor scenes), X-Humanoid ArtVIP,
  Extwin, imagine.io. The page gives no prices or licenses; those are
  not verified.
  https://docs.isaacsim.omniverse.nvidia.com/latest/assets/usd_assets_third_party.html

Outdoor nature:
- No official outdoor-nature environment pack was found. Forum threads over
  several years ask for outdoor scenes; staff answers point to importing your
  own (search summary).
  https://forums.developer.nvidia.com/t/outdoor-environments-in-isaac-sim-export-from-unreal-engine-or-similars/337061
- Isaac Lab has procedural terrain generators, and a contributed "Trail
  Terrains" module (from the Robotics and AI Institute): procedurally generated
  mountain-bike-style trails, with optional decorations that "place trees,
  roots, and rocks beside the trail", off by default; a task has ANYmal D walk
  them (search summary).
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/trail_terrains.html
- Water, animals, realistic vegetation: nothing ready-made found (not verified).

Costs: Isaac Sim's own assets are downloaded from NVIDIA's servers at no stated
charge; the Isaac Sim Asset License text could not be fetched (404), so its
terms are not verified.
https://docs.isaacsim.omniverse.nvidia.com/latest/common/licenses-isaac-sim.html

### Need 5: things that move on their own, and things that respond to pushes

- Rigid bodies, articulations (doors, drawers, cabinets are articulations),
  deformables and particles are simulated by PhysX and by Newton (MuJoCo-Warp,
  VBD, MPM solvers). https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0
- A shipped Isaac Sim example is "Franka Open Drawer" (named in a known issue).
  https://docs.isaacsim.omniverse.nvidia.com/latest/overview/known_issues.html
- People: the Replicator Agent extension (IRA) with companion extensions sets
  up "human characters and robots (Nova Carter, iw.hub) as actors"; in Isaac
  Sim 6.0 it moved to behavior trees and its 1.x config is not compatible with
  earlier versions. Requires full Isaac Sim. (search summary)
  https://docs.isaacsim.omniverse.nvidia.com/latest/action_and_event_data_generation/tutorial_replicator_agent.html
- Animals: none found (search summary of the same pages; not verified beyond).
- Whether animated people have collision that a robot can push: not verified.

### Need 6: ground truth separable from the learner's view

- PVA sensor gives "ground-truth pose, velocity, and acceleration", intended
  for "privileged observations"; the IMU is the realistic counterpart.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/pva.html
- Camera outputs include semantic and instance segmentation as separate
  requested data types, so they can be withheld from the learner.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/camera.html
- Frame Transformer reports relative and world poses for configured frames.
  https://isaac-sim.github.io/IsaacLab/main/source/concepts/sensors/index.html
- Object poses are available from the asset `.data` properties (as
  `ProxyArray`). https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0
- In reconstructed (Gaussian) scenes there are no per-object identities unless
  separate objects are added; one dataset variant includes "simulation
  objects". https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-NuRec

### Need 7: tens of thousands of ticks at reasonable speed

- Published numbers are for many parallel environments on large GPUs, not one
  environment on a 12 GB card: a rendered Cartpole camera benchmark at 1024
  environments reports about 31,587 collection frames per second (search
  summary; hardware and renderer not stated in the snippet).
  https://isaac-sim.github.io/IsaacLab/v3.0.0/source/developer-tools/benchmarking/run_benchmarks.html
- Tiled-rendering guidance mentions 512 cameras on "RTX 4090 GPUs or similar"
  (search summary). https://isaac-sim.github.io/IsaacLab/main/source/features/tiled_rendering.html
- Single-environment frames per second with one camera on an RTX 4070 SUPER:
  not verified -- no published figure found.
- Startup cost: full Isaac Sim compiles an RTX shader cache on first launch;
  older forum threads report multi-minute first starts (search summary).
  https://forums.developer.nvidia.com/t/extremely-slow-launch-about-5-minutes-dead-after-a-couple-minutes/361759
- Isaac Lab ships a benchmarking tool (`isaaclab benchmark runtime`) to measure
  this locally (search summary).
  https://docs.nvidia.com/isaaclab/developer-tools/benchmarking/run-benchmarks

### Need 8: path to a real small legged robot

- URDF import: `uv run --extra importers isaaclab -p
  scripts/tools/convert_urdf.py robot.urdf out_dir --merge_joints`. Works
  without Isaac Sim via the `importers` extra. MJCF import likewise. Mesh
  conversion requires Isaac Sim. Caveats: `<dont_collapse>` no longer
  supported; mimic-joint conversion is a no-op with a warning; multi-physics
  conversion "does not guarantee equivalent solver behavior."
  https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/import_new_asset.html
- Ready-made quadrupeds in Isaac Sim: Unitree Go2, Go1 (two variants), A1, B2,
  Aliengo, Laikago; Boston Dynamics Spot; ANYbotics ANYmal B, C, D;
  DeepRobotics X30, M20, Lite3; Addverb Trakr; plus the toy "Ant". No hexapod
  and no Mini Pupper.
  https://docs.isaacsim.omniverse.nvidia.com/latest/assets/usd_assets_robots_quadruped.html
- Isaac Sim ships Go2 and Spot locomotion policy examples; the Go2 one uses a
  flat-terrain policy trained in Isaac Lab (search summary).
  https://docs.isaacsim.omniverse.nvidia.com/6.0.1/robot_simulation/ext_isaacsim_robot_policy_example.html
- Newton's own examples include ANYmal C and D, G1 and H1; no Go2 example is
  listed. https://github.com/newton-physics/newton
- MangDang Mini Pupper: no Isaac model found. The vendor's ROS repo has a
  `mini_pupper_description` package (Apache-2.0), which would be the URDF
  source to import; whether it imports cleanly: not verified.
  https://github.com/mangdangroboticsclub/mini_pupper_ros
- A related caution: users simulating the earlier Stanford Pupper V2 in Isaac
  Gym reported the URDF "as-is doesn't work well because of the low masses of
  the legs" and zero effort/velocity limits (search summary).
  https://groups.google.com/g/stanford-quadrupeds/c/JtEt0tAY7_E
- Hiwonder hexapods: no Isaac model and no official URDF repository found;
  product listings mention Gazebo simulation and a URDF model for JetHexa
  (search summary). https://hiwonder.com/collections/hexapod-robot
- A walking controller or trained policy is needed before a legged robot can
  serve as the learner's body; ready-made ones exist for the listed commercial
  quadrupeds, none for Mini Pupper or hexapods (inferred from the lists above).

### Need 9: license terms for academic research

- Isaac Lab: BSD-3 (the `isaaclab_mimic` extension is Apache 2.0).
  https://github.com/isaac-sim/IsaacLab
- Newton: Apache-2.0 code, CC-BY-4.0 docs. https://github.com/newton-physics/newton
- Isaac Sim: the GitHub source is Apache 2.0, but building or running it needs
  the Omniverse Kit SDK, which is under the NVIDIA Omniverse license; assets
  are under a separate NVIDIA Isaac Sim Asset License.
  https://docs.isaacsim.omniverse.nvidia.com/latest/common/licenses-isaac-sim.html
- Omniverse: "As of May 2026, Omniverse is freely available for both
  development and production use with no NVIDIA AI Enterprise subscription
  required." Without a subscription, support is community-only. Governing
  terms are the NVIDIA Software License Agreement plus product-specific terms.
  https://docs.omniverse.nvidia.com/dev-guide/latest/common/NVIDIA_Omniverse_License_Agreement.html
- NVIDIA Software License Agreement restrictions relevant to a paper: the
  customer "may not distribute or disclose to third parties the results of
  benchmarking, competitive analysis" without NVIDIA's written permission
  (with an exception described in a linked NVIDIA document, not read); no
  reverse engineering of binaries; no redistribution except as granted. The
  software may collect configuration and usage data. No dedicated academic
  section was found in the part read.
  https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-software-license-agreement/
- NuRec scene dataset: CC-BY-4.0.
  https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-NuRec
- Whether the benchmarking clause applies to reporting learner results obtained
  inside Isaac Sim (as opposed to benchmarking the simulator): not verified;
  the exception document was not read.

## 5. Known pain points reported by users and in the docs

- Driver sensitivity. Forum reports tie crashes to specific driver branches
  (595.xx with Blackwell cards fixed by downgrading; crashes with a 580-open
  driver on an RTX 5090; a 4090 crash on Ubuntu 24.04 attributed to a
  non-validated driver) (search summary).
  https://forums.developer.nvidia.com/t/isaac-sim-5-1-gui-crash-access-violation-on-rtx-5070-ti-blackwell-fixed-by-driver-downgrade-to-591-74/365335 ,
  https://forums.developer.nvidia.com/t/isaac-sim-5-1-0-rc-19-crashes-on-startup-with-rtx-5090-and-nvidia-580-open-driver/374184
- Random crashes in 6.x: "Isaac Sim 6.0.1: random SIGSEGV in
  libcarb.taskingplugin.so" on an RTX 4090; 6.0.0 crash on RTX 5080 at startup
  (search summary).
  https://forums.developer.nvidia.com/t/isaac-sim-6-0-1-random-sigsegv-in-libcarb-taskingplugin-so-make-fcontext-on-rtx-4090/380249 ,
  https://forums.developer.nvidia.com/t/isaac-sim-6-0-0-crash-with-rtx-5080/373892
- Memory errors on 4070-class cards with older versions: a user with an RTX
  4070 reported memory errors in Isaac Sim and Lab, the same on a 12 GB
  machine (search summary).
  https://forums.developer.nvidia.com/t/memory-errors-in-isaac-sim-and-lab-on-windows-11-with-rtx-4070/326089
- Silent bad images: large tiled render products can come back black or
  corrupted "without an error" because of a roughly 4 GiB Vulkan buffer limit;
  the docs say to inspect images before training. The Newton Warp and OptiX
  renderers avoid this limit.
  https://isaac-sim.github.io/IsaacLab/main/source/refs/issues.html
- Stale camera data right after a reset, blank first frames, and a possible
  abort at shutdown if Kit is driven from a worker thread.
  https://isaac-sim.github.io/IsaacLab/main/source/refs/issues.html
- Depth quality: anti-aliasing can add noise to simulated depth (set the
  algorithm to None); in 6.2 and 6.3 depth sensor outputs cannot feed custom
  sensor-processing nodes.
  https://docs.isaacsim.omniverse.nvidia.com/latest/overview/known_issues.html
- URDF tooling: importer shares one material among assets with the same
  material name; exporter bugs reported in 6.0 (empty robot name).
  https://docs.isaacsim.omniverse.nvidia.com/latest/overview/known_issues.html ,
  https://forums.developer.nvidia.com/t/isaac-sim-6-0-0-usd-to-urdf-export-produces-empty-robot-name-attribute-breaks-re-import/373155
- API churn: the 2.x to 3.0 migration breaks quaternion order, data access,
  launch code and install method (section 2), and Isaac Sim 6.3 already removed
  things that 6.2 had (ROS 2 Humble, asset browsers, Ubuntu 22.04).
  https://docs.isaacsim.omniverse.nvidia.com/latest/overview/release_notes.html
- Backend combinations are task-specific: not every task supports every
  physics/renderer pair. https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0
- Search for user complaints specific to Isaac Lab 3.0 with Newton cameras
  returned nothing; absence of reports is not verified as absence of problems.

## 6. What changed in 2026 (summary)

- Isaac Sim 6.0 GA (June), 6.1 (September), 6.2 (October), 6.3 (December 18);
  a 7.0 alpha appeared in September.
  https://github.com/isaac-sim/IsaacSim/releases
- Isaac Lab 3.0 GA (October 20): Newton backend, optional Isaac Sim, uv-only
  install, three renderers, backend-neutral sensors.
  https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0
- Newton 1.0 GA was announced at GTC 2026 (search summary) and reached 1.9 by
  December. https://developer.nvidia.com/blog/newton-adds-contact-rich-manipulation-and-locomotion-capabilities-for-industrial-robotics ,
  https://github.com/newton-physics/newton/releases
- Omniverse licensing: free for development and production use as of May 2026.
  https://docs.omniverse.nvidia.com/dev-guide/latest/common/NVIDIA_Omniverse_License_Agreement.html
- Ubuntu 22.04 dropped and Ubuntu 26.04 added in Isaac Sim 6.3; tested Linux
  driver moved to 595.58.03.
  https://docs.isaacsim.omniverse.nvidia.com/latest/overview/release_notes.html ,
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html
- Determinism got explicit switches (Newton `deterministic_mode`, Warp global
  determinism for rendering, `--deterministic` flag).
  https://isaac-sim.github.io/IsaacLab/main/source/how-to/reproducibility.html

## 7. Strengths and weaknesses, side by side

Strengths (each sourced above):
- Three install tiers; the lightest (Newton) meets this machine's published
  requirements, needs no root, and installs with pip/uv.
- Camera outputs cover color, depth, normals and segmentation; lidar-style ray
  casting sees moving bodies on Newton; IMU and ground-truth PVA are separate
  sensors.
- Documented determinism modes for physics and for Newton rendering.
- Go2, Go1, A1, Spot, ANYmal and others ship as assets, with example
  locomotion policies for Go2 and Spot; URDF/MJCF import works without Isaac
  Sim.
- Real-place reconstructions (NuRec, 13 scenes, CC-BY-4.0) exist for indoor
  spaces.
- Permissive licenses for Isaac Lab and Newton; Omniverse free of charge.
- Very active development: monthly Newton releases, four Isaac Sim GA releases
  in 2026.

Weaknesses (each sourced above):
- Full Isaac Sim's published minimums (16 GB VRAM, tested driver 595.58.03) are
  not met by this machine; Isaac Lab's listed driver is not met either; the
  driver cannot be changed without root.
- The richest features (reconstructed real scenes, animated people, the full
  RTX output set, mesh conversion) need the RTX path, and several need full
  Isaac Sim.
- No ready-made outdoor nature worlds, no animals, no water found; outdoor is
  procedural terrain plus optional trees and rocks.
- Reconstructed scenes are mostly appearance: collision only where a mesh is
  included, no per-object identity, known visual artifacts.
- No discrete-action navigation task or free-floating camera task found
  ready-made; a legged body needs a walking controller underneath each
  discrete action.
- Determinism caveats: best-effort on OvPhysX, an open CPU PhysX
  reproducibility bug, no stated guarantee for path-traced images, and a
  performance and memory cost for deterministic modes.
- No Mini Pupper or hexapod model; hobby-robot URDFs have a history of needing
  mass and limit fixes.
- Fast-moving APIs: code written against one release needs migration for the
  next; Isaac Lab 3.0.0 already trails Isaac Sim by one release.
- No published single-environment speed figure for a 12 GB card.

## 8. Items left unverified

- Whether Isaac Sim 6.3 or Isaac Lab 3.0 start and render on driver 580 with
  12 GB (nothing was run).
- The exact 580.x driver sub-version on the machine versus the validated
  580.95.05.
- Single-environment tick rate with camera plus depth on this GPU.
- Discrete action support and `num_envs=1` behavior in Isaac Lab 3.0.
- Which camera outputs the Newton Warp renderer really supports (two doc pages
  disagree).
- Isaac Sim Asset License terms; third-party asset prices and licenses.
- Scope of the benchmarking-disclosure clause for academic papers.
- Whether animated people collide with or react to a robot.
- Whether the Mini Pupper URDF imports cleanly.
