# MuJoCo as the 3-D simulation environment: fact check (2026-12-19)

Scope: MuJoCo (Google DeepMind physics library) and the tools around it, checked against the
project's nine needs and against the target machine. This document reports facts only; it does not
recommend for or against.

How to read the sourcing: every claim is followed by the URL it was read from. "(search summary)"
means only a search-result snippet was seen, not the page itself. "Not verified" means no source
was found. Pages were read through a fetch tool that summarizes page text, so exact wording should
be re-checked at the URL before it is quoted in a paper. Nothing was installed or run.

## 1. Headline facts

- Current version is MuJoCo 4.2.0, released December 16, 2026. https://github.com/google-deepmind/mujoco/releases
- MuJoCo 4.0.0 (November 6, 2026) was a major release. Later: 4.0.1 (November 11), 4.1.0
  (December 1), 4.2.0 (December 16). https://github.com/google-deepmind/mujoco/releases
- The 4.x Python packages support Python 3.11 through 3.15. Python 3.10 was removed in 4.0.0
  ("Removed support for Python 3.10, now that it's deprecated upstream").
  https://mujoco.readthedocs.io/en/latest/changelog.html and wheel list at https://pypi.org/simple/mujoco-core/
- License: Apache 2.0 for MuJoCo and its Python bindings. https://pypi.org/project/mujoco/
- There are now two renderers. The classic one is described as a "fixed-function OpenGL 1.5
  renderer, now in maintenance mode"; the new one is based on Google's Filament engine and is
  "recommended ... for new applications". https://mujoco.readthedocs.io/en/latest/programming/rendering.html
- The GPU version is MuJoCo Warp (maintained jointly by NVIDIA and Google DeepMind), which
  includes a batch ray-traced camera renderer. https://github.com/google-deepmind/mujoco_warp
- Published outdoor nature content for MuJoCo is thin: only small procedurally generated
  "forest" obstacle scenes for drone and quadruped projects were found; no published
  photorealistic forest or nature scene library was found (details in section 5.4).

## 2. Versions, release dates, maintenance

### MuJoCo core

- Release cadence in the last four months: 3.12.0 (August 20, 2026), 3.13.0 (September 8),
  3.14.0 (September 22), 3.15.0 (October 5), 3.16.0 (October 14), 3.17.0 (October 22), 4.0.0
  (November 6), 4.0.1 (November 11), 4.1.0 (December 1), 4.2.0 (December 16).
  https://github.com/google-deepmind/mujoco/releases
- The maintainers say "the middle version number simply marks breaking changes", and that there
  were 39 releases between 3.0 and 4.0. https://github.com/google-deepmind/mujoco/discussions/3773
- Repository numbers on 2026-12-19: 19.1k stars, 2.3k forks, 197 open issues, 299 open pull
  requests, 7,398 commits on main. https://github.com/google-deepmind/mujoco
- Maintainers report about 3.6 million PyPI downloads a month.
  https://github.com/google-deepmind/mujoco/discussions/3773

### What changed in 2026

- Python distribution split (4.0.0) into `mujoco-core` (bindings plus C library, depends only on
  numpy), `mujoco-studio` (Studio viewer plus Filament renderer bindings) and `mujoco` (a
  metapackage that installs everything). Upgrading from 3.x with pip needs an uninstall first.
  https://mujoco.readthedocs.io/en/latest/changelog.html and https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/python.rst
- MuJoCo Studio became the default viewer, replacing the old `simulate` viewer; it also runs in a
  browser (live.mujoco.org) and has a web mode (`--gfx=web`) that streams a session from a
  remote or GPU-less machine. https://github.com/google-deepmind/mujoco/discussions/3773
- Filament renderer (`mjrf`): metallic-roughness (physically based) materials, HDR image-based
  lighting, soft shadows, tone mapping, ambient occlusion, bloom, fog, and multi-camera color,
  depth and segmentation outputs. https://github.com/google-deepmind/mujoco/discussions/3773
- Speculative contacts (4.0.0) stop fast or thin objects from tunneling; in 4.0 they cover
  convex primitives and meshes on CPU only, and "heightfields, SDFs, flexes, MJX and MuJoCo Warp
  will follow". https://github.com/google-deepmind/mujoco/discussions/3773
- Batch stepping API (3.17.0, `mujoco.batch`) whose "results are bit-identical to a plain loop
  at any thread count". https://mujoco.readthedocs.io/en/latest/changelog.html
- 4.1.0: CPU stepping about 1.4x faster on average. https://github.com/google-deepmind/mujoco/releases
- 4.1.0: fisheye camera projection; Filament material colors now interpreted as linear, and
  tone mapping, shadow and ambient occlusion defaults changed (breaking; the changelog gives a
  block to restore old defaults). https://mujoco.readthedocs.io/en/latest/changelog.html
- 4.2.0: ray casting accelerated (2x to 8x in some cases), `mj_multiRay` now matches `mj_ray`
  exactly, height-field and mesh rays no longer miss grazing hits, height-field contact
  corrections that change contact sets on existing height-field models.
  https://mujoco.readthedocs.io/en/latest/changelog.html
- Unreleased (in the changelog's upcoming section): texture sourcing for height fields and
  twelve procedural texture builtins; a fix for a Python 3.11 import error in the Filament
  renderer module. https://mujoco.readthedocs.io/en/latest/changelog.html
- Many breaking changes landed in 2026 (removed `composite` element and `cable` plugin, changed
  tendon side-site semantics, changed actuator `dampratio`, changed Filament defaults, removed
  per-geom `solmix`, and more). https://mujoco.readthedocs.io/en/latest/changelog.html

### MuJoCo Warp (GPU)

- `mujoco-warp` on PyPI is version 4.2.0 (uploaded 2026-12-16), requires Python >= 3.11, depends
  on `mujoco-core>=4.1.0` and `warp-lang>=1.20`. First PyPI release 2026-01-08; 30 releases in
  2026. https://pypi.org/pypi/mujoco-warp/json
- Repository: 1.7k stars, 42 open issues, 50 open pull requests, Apache 2.0.
  https://github.com/google-deepmind/mujoco_warp
- Not supported relative to CPU MuJoCo: PGS solver, plugin actuators and sensors, some noslip
  combinations; flex support is experimental. https://github.com/google-deepmind/mujoco_warp
- It uses float32 where MuJoCo uses float64, and does not auto-reset unstable worlds.
  https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- For a single simulation it "is expected" to be slower per step than CPU MuJoCo; it is built
  for throughput across many parallel worlds. https://mujoco.readthedocs.io/en/latest/mjwarp/index.html

### MJX

- `mujoco-mjx` is at 4.2.0 (2026-12-16), Python >= 3.11. Note a gap in its release list: 3.9.0
  (2026-05-27) is followed directly by 4.0.0 (2026-11-06). https://pypi.org/pypi/mujoco-mjx/json
- MJX now has two implementations: MJX-JAX (JAX re-implementation, "a good fit for small scenes"
  and gradients) and MJX-Warp; the docs "point users to MJX-Warp otherwise".
  https://mujoco.readthedocs.io/en/latest/mjx.html
- Batch rendering is listed only for MJX-Warp; ray casting against meshes and height fields is
  slow in MJX-JAX. https://mujoco.readthedocs.io/en/latest/mjx.html

### MuJoCo Playground

- Playground 1.0 was announced together with MuJoCo 4.0.
  https://github.com/google-deepmind/mujoco/discussions/3773
- It is now built on `reaf-sim`, MuJoCo and MuJoCo Warp (PyTorch based); install examples
  require `playground>=1.1`, Python 3.12 to 3.15, with uv. The environments listed on the
  front page are manipulation (SO-101 arm, YAM) and whole-body motion tracking; the front page
  lists no quadruped, no rough terrain and no navigation task.
  https://github.com/google-deepmind/mujoco_playground
- The older JAX/MJX/Brax environments from the RSS 2025 paper (which included legged
  locomotion) remain in the repository under `rss2025` but are no longer published to PyPI
  after `playground==0.2.0`. https://github.com/google-deepmind/mujoco_playground
- 2.4k stars, 22 open issues, Apache 2.0, "not an officially supported Google product".
  https://github.com/google-deepmind/mujoco_playground

### mjlab (third party)

- mjlab combines the Isaac Lab manager-style API with MuJoCo Warp; 3.6k stars, Apache 2.0,
  NVIDIA GPU required for training. https://github.com/mujocolab/mjlab
- It provides a GPU RGB-D camera sensor and a GPU ray-cast sensor (section 3).
  https://mujocolab.github.io/mjlab/main/source/sensors/rgbd_camera.html

## 3. Need 1: egocentric sensor stream (color, depth, 2-D lidar, self-motion)

### Color, depth and segmentation images

- The Python helper `mujoco.Renderer` (classic OpenGL) returns color as (H, W, 3) uint8, depth
  as (H, W) float32 in meters, and segmentation as (H, W, 2) int32 (object id and object type,
  -1 for background), from any named camera, including one attached to a moving body.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md
- Stated pitfalls: offscreen resolution cannot exceed the size pre-allocated in the model;
  renderers must be freed or GL contexts run out; `render()` reuses its buffer so frames must be
  copied. https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md
- The Filament renderer is used from Python through `mujoco.mjrf` and
  `mujoco.rendering.filament` (`ModelScene`, `Renderer`, `View`); its draw modes include depth
  and segmentation by id or color. https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/python.rst
  and https://mujoco.readthedocs.io/en/latest/programming/rendering.html
- MuJoCo Warp's batch renderer produces color and depth on the GPU for many worlds; the docs
  describe it as "a single hit raycaster optimized for high throughput and low fidelity", with
  no global illumination and no physically based materials.
  https://mujoco.readthedocs.io/en/latest/mjwarp/index.html

### Lidar and ray sensors

- There is no dedicated lidar sensor type. The built-in ray sensor is `rangefinder`. It can be
  attached to a site (one ray) or to a camera (one ray per pixel), and its `data` attribute can
  return, per ray: `dist`, `dir`, `origin`, `point`, `normal`, `depth` (distance from the camera
  plane, "depth images in the computer graphics sense"); -1 when nothing is hit.
  https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst
- The C/Python function `mj_multiRay` casts many rays from one point and returns distances,
  geom ids and optionally normals, with a cutoff distance; this is the usual way to build a
  2-D lidar scan (a fan of rays in a plane).
  https://github.com/google-deepmind/mujoco/blob/main/doc/APIreference/APIfunctions.rst
- Rays skip geoms that are fully transparent (alpha 0), can exclude one body (the robot
  itself), can exclude static geoms, and can be filtered by geom group.
  https://github.com/google-deepmind/mujoco/blob/main/src/engine/engine_ray.c
- An open feature request (October 13, 2026) asks for "native GPU-accelerated LiDAR point cloud
  generation similar to Gazebo", stating that today users convert depth images to point clouds
  themselves; no maintainer reply was visible. https://github.com/google-deepmind/mujoco/issues/3688
- An open bug (November 13, 2026): camera-attached rangefinder and `camprojection` use the
  wrong principal point. https://github.com/google-deepmind/mujoco/issues/3887
- MuJoCo Warp accelerates `ray`, `rays` and rangefinder sensors with GPU bounding-volume
  hierarchies; camera sensors there do not model lens distortion.
  https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- mjlab's ray-cast sensor offers grid and pinhole-camera ray patterns (a ring pattern appears
  in one example) and returns hit distances, hit positions and normals.
  https://mujocolab.github.io/mjlab/main/source/sensors/raycast_sensor.html
- No sensor noise, dropout or intensity model for lidar was found in the core docs beyond the
  generic per-sensor `noise` attribute. https://mujoco.readthedocs.io/en/latest/XMLreference.html

### Self-motion signals

- 4.0 fixed accelerometer and `framelinacc` so they report gravity on static and mocap bodies,
  which confirms accelerometer-type sensors exist. https://mujoco.readthedocs.io/en/latest/changelog.html
- Joint positions and velocities (`qpos`, `qvel`) are part of the simulation state and
  readable every tick. https://github.com/google-deepmind/mujoco/blob/main/include/mujoco/mjtype.h
- The Mini Pupper 4 MuJoCo model is described as including an IMU.
  https://github.com/mangdangroboticsclub/mini-pupper-4-sim
- The full list of built-in sensor types (gyro, velocimeter, frame sensors and so on) was not
  read in this check: not verified here.

### Floating camera

- A camera can be defined with a position, orientation and field of view and optionally a
  parent body (as mjlab does when it creates cameras).
  https://mujocolab.github.io/mjlab/main/source/sensors/rgbd_camera.html
- A body flagged `mocap` has its pose written directly from user code each step
  (`mjData.mocap_pos`, `mocap_quat`), which is the documented way to move a body kinematically.
  https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst

## 4. Needs 2 and 3: stepping from Python, and exact repeatability

### Stepping

- `mj_step` advances one timestep from Python; rendering is called separately, so the caller
  decides how many physics steps make one tick and when to render.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md
- A discrete action set is not a built-in concept; the user maps each action to controls,
  mocap poses or a low-level gait controller (no source needed; this follows from the API
  being a physics library).
- For a legged robot, each discrete action (for example "step forward") needs a walking
  controller or trained policy underneath; none ships with the core library. Playground 1.x
  and mjlab provide trained-policy workflows, mainly for the Unitree G1 humanoid.
  https://github.com/google-deepmind/mujoco_playground and https://github.com/mujocolab/mjlab

### What the docs promise about physics determinism

- "MuJoCo's simulation pipeline is entirely deterministic and reproducible - if a state in a
  trajectory is saved and reloaded and mj_step called again, the resulting next state will be
  identical." https://github.com/google-deepmind/mujoco/blob/main/doc/computation/index.rst
- Caveat 1: all of the integration state must be saved, including solver warm-start
  accelerations, "if bit-wise equality is required".
  https://github.com/google-deepmind/mujoco/blob/main/doc/computation/index.rst
- Caveat 2: "Exact reproducibility is only guaranteed within a single version, on the same
  architecture"; an initial state plus an open-loop control sequence gives an identical
  trajectory within one version but "will likely be different between MuJoCo versions or
  different operating systems". https://github.com/google-deepmind/mujoco/blob/main/doc/computation/index.rst
- "The pipeline output of two mjData instances with the same integration state will be
  identical." https://mujoco.readthedocs.io/en/latest/programming/simulation.html
- Multi-threaded batch stepping: "Results are bit-identical to a serial loop over one mjData
  per simulation, at any thread count." https://mujoco.readthedocs.io/en/latest/programming/simulation.html
- There is no random number generator inside the physics, so "seed" only matters for
  whatever the user's own code randomizes (scene generation, sensor noise): this is an
  inference from the determinism statement above, not a quoted sentence.
- Consequence of caveat 2 for a long project: pin the exact MuJoCo version. With a release
  every two weeks and frequent breaking changes (section 2), replaying old recordings on a
  newer version is not promised to match.

### Ray sensors

- Ray casting runs on the CPU inside the same deterministic pipeline; 4.2.0 states that
  `mj_multiRay` now matches `mj_ray` exactly. https://mujoco.readthedocs.io/en/latest/changelog.html
- No separate written guarantee specific to ray sensors was found: not verified beyond the
  general pipeline statement.

### Rendered images

- No statement about bit-exact repeatability of rendered images was found in the rendering
  chapter or in the rendering guide. https://mujoco.readthedocs.io/en/latest/programming/rendering.html
  and https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md
- An open bug against the Filament renderer (4.0.1 and main, Linux, November 21, 2026) reports
  that frames from identically built renderers differ where two surfaces are coplanar: "Six
  separate runs produced six different frames" (hundreds to thousands of pixels). A fix was
  proposed in pull request 3938; both were still open and without maintainer reply when read.
  https://github.com/google-deepmind/mujoco/issues/3937
- The Filament renderer is asynchronous and retained-mode, unlike the classic renderer, which
  rebuilds the scene every frame. https://mujoco.readthedocs.io/en/latest/programming/rendering.html
- Classic OpenGL renderer through EGL on one GPU and driver: whether repeated renders are
  bit-identical is not stated anywhere found: not verified. It would have to be tested.
- The camera-attached `rangefinder` gives a depth image computed by CPU ray casting rather than
  by the GPU, so it falls under the physics determinism statement, not the renderer.
  https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst

### GPU (MuJoCo Warp) determinism

- "By default, GPU execution in MJWarp is non-deterministic". Setting
  `m.opt.deterministic = True` gives "bitwise run-to-run reproducibility on the same GPU with
  the same nworld", provided contact and constraint buffers do not overflow; it costs memory
  and speed. CPU execution of Warp is deterministic by default.
  https://github.com/google-deepmind/mujoco/blob/main/doc/mjwarp/index.rst
- Isaac Lab's documentation states that MuJoCo on the CPU "is already reproducible", and that
  without Warp's deterministic mode "a tiled camera can render a few pixels differently from
  identical simulation state". https://isaac-sim.github.io/IsaacLab/main/source/how-to/reproducibility.html

## 5. Need 4: rich, realistic worlds

### 5.1 Loading a scanned indoor mesh: what it takes and the limits

- Mesh formats accepted: binary STL, OBJ, and MuJoCo's own MSH; anything else must be
  converted first. https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst
- glTF is not accepted; adding it is an open request from November 10, 2026.
  https://github.com/google-deepmind/mujoco/issues/3807
- USD files can be referenced as assets when the `mujoco-usd` package is installed (prebuilt
  for Python 3.11 to 3.13 on Linux x86_64).
  https://github.com/google-deepmind/mujoco/blob/main/doc/OpenUSD/importing.rst and
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/python.rst
- Open USD bugs from November 2026: materials (metallic and roughness wrong, color tint lost
  with texture), camera clipping range off by 100x, colors copied between linear and sRGB
  without conversion. https://github.com/google-deepmind/mujoco/issues/3991 ,
  https://github.com/google-deepmind/mujoco/issues/3990 , https://github.com/google-deepmind/mujoco/issues/3930
- The central limit is collision. "While any collection of triangles can be loaded as a mesh
  and rendered, collision detection works with the convex hull of the mesh."
  https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst
- So a scanned room loaded as one mesh collides as one solid block. A scan-export tool states
  this directly: "The scan mesh is visual only, because MuJoCo collides any mesh as its convex
  hull"; it builds collision from a floor plane plus one box per detected object and notes
  "Walls and undetected furniture do not collide".
  https://github.com/reality-opened/openreality/releases/tag/v0.4.0
- Documented ways around it: split the mesh into convex pieces offline (the MuJoCo guide names
  CoACD and `mjfit`), use primitives, or use a signed-distance-field plugin (mesh option
  `needsdf`, octree depth default 6).
  https://github.com/google-deepmind/mujoco/blob/main/doc/skills/spec_editing/SKILL.md and
  https://github.com/google-deepmind/mujoco/blob/main/include/mujoco/mjspecmacro.h
- One 2026 paper reports about 79 seconds of convex decomposition per asset (search summary).
  https://arxiv.org/pdf/2610.03453
- A hard numeric limit on mesh vertex count or texture size was not found: not verified.
  3.15.0 mentions a fix for 64-bit model sizes in binary model files, which implies very large
  models are intended to work. https://mujoco.readthedocs.io/en/latest/changelog.html
- Materials: the classic renderer uses a Phong lighting model; Filament uses physically based
  shading for materials that carry physical properties and a Phong-style fallback otherwise.
  https://mujoco.readthedocs.io/en/latest/programming/rendering.html
- A long-standing open request "Supporting PBR" (June 2025) is still among the most upvoted
  open issues. https://github.com/google-deepmind/mujoco/issues?q=is%3Aissue+is%3Aopen+sort%3Areactions-%2B1-desc
- Scanned meshes usually come with many texture pages per mesh; how MuJoCo handles a single
  mesh with many materials was not checked: not verified. 4.1.0 added per-face texture
  coordinates (`facetexcoord`). https://mujoco.readthedocs.io/en/latest/changelog.html

### 5.2 Ready-made indoor environments

- MolmoSpaces (Allen Institute for AI, 2026): over 230,000 indoor scenes (iTHOR-120,
  ProcTHOR-10K, ProcTHOR-Objaverse, Holodeck), from single rooms to 10+ room homes, offices,
  classrooms, hospitals, museums, with 130,000+ object assets, provided in MuJoCo's MJCF format.
  Navigation is an explicit task. https://allenai.org/blog/molmospaces
- These scenes are synthetic (hand-built or procedurally generated), not scans of real places.
  https://allenai.org/blog/molmospaces
- MolmoSpaces code is Apache 2.0; data is CC BY 4.0 and ODC-BY 1.0, with some Objaverse assets
  non-commercial; install offers a classic-renderer extra and a `mujoco-filament` extra; robots
  are arms, a wheeled dual-arm robot and the Unitree G1 humanoid (no quadruped listed); it also
  includes Microsoft Rocketbox human avatars; the main branch is marked "Upgrades in progress".
  https://github.com/allenai/molmospaces
- Published scans of real buildings (Matterport3D, HM3D, Replica, ScanNet) packaged for
  MuJoCo: none found in two searches. Not verified that none exist.
- RoboCasa (kitchens, MuJoCo based) appeared only in a comparison table: 120 scenes, no
  multi-room scenes (search summary). https://arxiv.org/abs/2602.11337

### 5.3 Gaussian-splat and photorealistic renderers that attach to MuJoCo

- MuJoCo Warp's own batch renderer lists Gaussian splats among supported content; splats are
  ray-traced with a dedicated bounding-volume hierarchy and composited with physical occlusion.
  https://github.com/google-deepmind/mujoco_warp and https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- MuGS (MIT license, 74 stars): MuJoCo renders robot and objects, a splat model renders the
  background, alpha-blended. Needs PyTorch and gsplat. Reference GPU is a 24 GB RTX 4090; peak
  memory is reported as 0.1 GB for a single environment. Stated limits: no scale calibration,
  black or noisy frames when the camera leaves the region covered by the capture, camera
  alignment only (no collision geometry from the splat), no depth output listed. Bundled
  example scenes are indoor. https://github.com/Renforce-Dynamics/MuGS
- DISCOVERSE (MIT license, 535 stars, IROS 2025): MuJoCo physics plus splat rendering, with
  color, depth, lidar (via Taichi) and point-cloud sensors; robots are arms and a wheeled
  mobile base, no legged robot listed; needs CUDA 11.8+ for splat rendering; Docker optional;
  most recent dated update on the page is February 2025. https://github.com/TATP-233/DISCOVERSE
- LEGS (arXiv, June 2026): MuJoCo physics with a splat background from a handheld capture, for
  humanoid tasks (search summary). https://arxiv.org/abs/2606.01458
- A community project runs a Unitree Go2 in MuJoCo with splat rendering for image-goal
  navigation (search summary). https://github.com/leiyu-dev/Image_nav
- GS-Playground (RSS 2026) is splat-based but its physics engine is MotrixSim, not MuJoCo
  (search summary). https://gsplayground.github.io/
- Unreal Robotics Lab pairs Unreal Engine rendering with MuJoCo physics, motivated by the gap
  between photorealistic rendering and accurate physics. https://arxiv.org/abs/2504.14135
- Common limit of all splat approaches: the splat supplies appearance only; collision geometry
  must be built separately (see the MuGS limits above).

### 5.4 Outdoor nature: terrain, vegetation, rocks, water

Terrain (height fields):

- Height fields load from a PNG (gray level is elevation) or a binary file, or are filled in
  at run time; data is normalized to 0-1 and scaled by the geom size. They can only be attached
  to the world body (they cannot move). https://github.com/google-deepmind/mujoco/blob/main/doc/overview.rst
  and https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst
- Collision treats the field as triangular prisms. Contacts between a height field and one
  geom are capped (the reference says 50, an overview page says 64) and extras are discarded;
  the docs advise that terrain features "should be large compared to the geoms". Collisions
  with planes and other height fields are not supported.
  https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst and
  https://github.com/google-deepmind/mujoco/blob/main/doc/overview.rst
- Speculative (anti-tunneling) contacts do not yet cover height fields.
  https://github.com/google-deepmind/mujoco/discussions/3773
- 4.2.0 corrected height-field contacts and ray misses, which shows this area was still being
  fixed in December 2026. https://mujoco.readthedocs.io/en/latest/changelog.html
- An older issue reports missed contacts at high elevation values (search summary).
  https://github.com/google-deepmind/mujoco/issues/1164
- Texture sourcing for height fields is in the unreleased section of the changelog, so as of
  4.2.0 height-field texturing is limited to the material of the referencing geom.
  https://mujoco.readthedocs.io/en/latest/changelog.html
- Terrain generators found: mjlab terrain API (procedural height-field and primitive
  terrains; search summary) https://deepwiki.com/mujocolab/mjlab/6.8-export-api ; Unitree's
  `terrain_tool` for stairs, rough ground and height maps (search summary; old)
  https://github.com/unitreerobotics/unitree_mujoco ; several small community generators
  (search summary) https://github.com/TotallyNotMinh/Bipedal-Locomotion . None was found that
  imports real elevation data together with rocks and vegetation.

Vegetation, rocks and published nature scenes:

- Published "forest" scenes for MuJoCo that were found are procedural obstacle fields for
  drones and one quadruped study, generated by code: a Skydio X2 lidar project ("Terrain,
  trees, rocks and pad textures are generated by code")
  https://github.com/Aeromaddy123/drone-lidar-nav-rl ; a seeded random forest generator for
  quadrotor flight (search summary) https://github.com/tavelarocque/forest-flight ; a
  multi-drone gym with FOREST and URBAN obstacle types (search summary)
  https://arxiv.org/pdf/2606.08039 ; a Go1 quadruped forest navigation study that used lidar
  beams rather than color images (search summary) https://arxiv.org/pdf/2608.07542
- No published photorealistic forest, park or natural landscape scene set for MuJoCo was found.
  Not verified that none exists.
- Infinigen (procedural nature generator) does not export nature scenes to MuJoCo: its MJCF
  export covers single articulated objects only; whole-scene export is USD, tested only for
  indoor scenes in Isaac Sim, "not nature scenes or any other simulator"; for large nature
  scenes the docs say to turn off trees and scattered objects and warn the result "may also be
  unusably large" (search summary). https://infinigen.cs.princeton.edu/docs/latest/ExportingToSimulators.html
- Vegetation in MuJoCo is ordinary mesh or primitive geometry: leaves and grass do not bend
  unless modeled as deformable "flex" bodies, and every collidable piece must be convex or
  decomposed (from the mesh collision rule in 5.1). No wind-driven foliage system was found.
- The MJCF-from-SDF converter keeps only the diffuse texture of physically based materials
  (search summary). https://github.com/gazebosim/gz-mujoco/tree/main/sdformat_mjcf

Water:

- "Proper simulation of fluid dynamics is beyond the scope of MuJoCo". It offers two stateless
  drag models (set by medium density and viscosity, with optional wind) that suffice for
  "flying and swimming"; there is no water surface, flow, or splash simulation.
  https://github.com/google-deepmind/mujoco/blob/main/doc/computation/fluid.rst
- Planar reflections exist in both renderers (a flat reflective plane can stand in for still
  water visually). https://mujoco.readthedocs.io/en/latest/changelog.html

Sky and atmosphere:

- Filament supports an environment-map light from a texture, a skybox, horizon haze, and fog.
  https://mujoco.readthedocs.io/en/latest/programming/rendering.html and
  https://mujoco.readthedocs.io/en/latest/changelog.html

### 5.5 Color rendering quality

- Classic renderer: fixed-function OpenGL 1.5, Phong lighting, shadows and reflections via
  extra passes, no tone mapping, in maintenance mode.
  https://mujoco.readthedocs.io/en/latest/programming/rendering.html
- Filament renderer: physically based materials, image-based lighting, soft shadows (pcf, vsm
  or pcss), tone mapping (default "pbr_neutral"), ambient occlusion, bloom; OpenGL or Vulkan.
  https://mujoco.readthedocs.io/en/latest/programming/rendering.html
- The Filament path is new and still moving: defaults for color interpretation, tone mapping,
  shadows and ambient occlusion changed in 4.1.0 (three weeks before this check), so the same
  scene renders with different colors on 4.0 and 4.1 unless old defaults are restored.
  https://mujoco.readthedocs.io/en/latest/changelog.html
- Open Filament issues in November-December 2026 include: an ambient-occlusion setting ignored
  since 4.0.1 https://github.com/google-deepmind/mujoco/issues/3933 ; non-repeatable draw
  order for coplanar faces https://github.com/google-deepmind/mujoco/issues/3937 ; a request
  for 16-bit float color targets https://github.com/google-deepmind/mujoco/issues/3683 ; a
  Filament crash on Python 3.11, closed December 18, 2026
  https://github.com/google-deepmind/mujoco/issues/3726
- MuJoCo Warp's renderer is explicitly "low fidelity".
  https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- No path tracer ships with MuJoCo; photorealism from real captures comes only through the
  splat add-ons in 5.3 or through an external engine (Unreal).

## 6. Need 5: things that move on their own, and things that respond when pushed

- Scripted movers: a `mocap` body is fixed for the dynamics but its pose is set by user code
  every step; it can push other bodies through contact, or drive a regular body through a soft
  weld. Mocap bodies do not collide with static geometry.
  https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst and
  https://github.com/google-deepmind/mujoco/blob/main/doc/programming/visualization.rst
- Pushable things: any body with joints (a free joint for a loose object, a hinge for a door)
  responds to contact; this is the core function of the engine. MolmoSpaces scenes are
  described as having "many articulated assets" and movable objects.
  https://github.com/allenai/molmospaces
- Infinigen can export single articulated objects (door, dishwasher, lamp, toaster) as MJCF
  (search summary). https://infinigen.cs.princeton.edu/docs/latest/ExportingToSimulators.html
- People: MolmoSpaces bundles Rocketbox human avatars https://github.com/allenai/molmospaces ;
  one bipedal-robot paper simulates scripted moving pedestrians in MuJoCo (search summary)
  https://arxiv.org/abs/2503.12538 ; the menagerie has a dozen humanoid robot models
  https://github.com/google-deepmind/mujoco_menagerie . No ready-made pedestrian or crowd
  package for MuJoCo was found.
- Animals: no ready-made autonomous animal agents were found in this check. dm_control (4.8k
  stars, Apache 2.0) is the DeepMind library that has historically carried animal models, but
  its front page does not list them: not verified. https://github.com/google-deepmind/dm_control
- Anything that walks on its own needs its own controller or policy; MuJoCo supplies the body,
  not the behavior.
- Sleeping: recent versions put resting bodies to sleep and wake them on contact, which helps
  scenes with many loose objects. https://github.com/google-deepmind/mujoco/blob/main/doc/XMLreference.rst

## 7. Need 6: ground truth separable from what the learner sees

- Ground truth lives in `mjData` and `mjModel` (body and geom poses, names, ids, contacts) and
  is read by the scoring code directly; the learner only gets what the wrapper chooses to pass
  on. 4.0 added quaternion pose fields for geoms and sites to `mjData`.
  https://mujoco.readthedocs.io/en/latest/changelog.html
- Segmentation rendering gives per-pixel object id and object type, as a separate render pass
  from the color image. https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md
- Ray functions return the id of the geom each ray hit.
  https://github.com/google-deepmind/mujoco/blob/main/doc/APIreference/APIfunctions.rst
- Semantic labels (category names) are whatever the scene author put in body and geom names;
  a raw scanned mesh is one geom and therefore one identity unless it is segmented beforehand
  (follows from 5.1).

## 8. Need 7: tens of thousands of ticks at reasonable speed

- Physics: third-party figures put CPU MuJoCo at thousands of steps per second for humanoid
  and quadruped models per thread, and about 17K-25K steps per second multi-threaded in one
  2026 paper (search summary). https://arxiv.org/pdf/2612.16265 . 4.1.0 reports CPU stepping
  about 1.4x faster on average. https://github.com/google-deepmind/mujoco/releases
- Rendering: no published frames-per-second figure for `mujoco.Renderer` or the Filament
  renderer at a given resolution was found: not verified.
- Ray casting: 4.2.0 reports 2x to 8x faster ray casting in some cases.
  https://mujoco.readthedocs.io/en/latest/changelog.html
- GPU batch: MuJoCo Warp claims its renderer can reach "millions of frames per second" across
  parallel worlds, without figures on the page; rendering cost scales linearly with pixel
  count and camera count; primitives are cheaper than meshes or height fields.
  https://github.com/google-deepmind/mujoco_warp and https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- Scene size is the open question for this project: step and render cost for a building-scale
  scene with thousands of convex pieces was not found in any source: not verified.

## 9. Need 8: path to a real small legged robot

- URDF import is built in. URDF "can only represent a subset" of MuJoCo's features; a custom
  `<mujoco>` block inside the URDF sets compiler options (mesh directory, inertia fixes,
  keeping visual geometry); URDF files are not schema-checked, so mistyped attributes are
  silently ignored. https://github.com/google-deepmind/mujoco/blob/main/doc/modeling.rst
- URDF has no actuators, so they are added after import (search summary).
  https://github.com/aidatatools/mujoco4-robot-lab
- MuJoCo Menagerie (DeepMind-curated models, 4.6k stars) includes quadrupeds: Unitree Go2, Go1,
  A1 (BSD-3-Clause), Boston Dynamics Spot, ANYmal B and C, Google Barkour v0 and vB. It lists
  no hexapod, no Mini Pupper and no Hiwonder robot. https://github.com/google-deepmind/mujoco_menagerie
- The menagerie Go2 was derived from Unitree's URDF by an eight-step manual process (mesh
  conversion, load URDF, save MJCF, add free joint, tune foot contacts); its page mentions no
  IMU, camera or lidar. https://github.com/google-deepmind/mujoco_menagerie/tree/main/unitree_go2
- MangDang publishes an official Mini Pupper 4 simulation repository (Apache 2.0, 33 commits,
  13 stars) with MJCF and URDF models for three variants, fitted servo models, calibration
  data, mjlab environments on MuJoCo Warp, and a CPU path on plain MuJoCo. Requirements: uv
  0.12.7+, Python 3.12, and for the GPU environments an NVIDIA driver 580 or newer. A companion
  repository is said to ship policies that "run on the robots". An IMU is modeled; lidar and
  camera are described as optional accessories and no sensor model for them is described.
  https://github.com/mangdangroboticsclub/mini-pupper-4-sim
- Community Mini Pupper 2 and Pupper v3 MuJoCo models exist (search summary).
  https://github.com/aidatatools/mujoco4-robot-lab and https://github.com/G-Levine/pupper_v3_description
- Hexapods: no Hiwonder (SpiderPi, JetHexa) MuJoCo model was found. Several hobby hexapod
  MJCF models exist, including a PhantomX-style one (search summary).
  https://github.com/Eth4ck1e/hexapod-ai and https://github.com/mominahaq/hexapod-mujoco-sim
- Unitree maintains `unitree_mujoco` for its robots (search summary; not read).
  https://github.com/unitreerobotics/unitree_mujoco

## 10. Need 9: license for academic research

- MuJoCo, MuJoCo Warp, MJX, Playground, mjlab, dm_control: Apache 2.0.
  https://pypi.org/project/mujoco/ , https://github.com/google-deepmind/mujoco_warp ,
  https://github.com/google-deepmind/mujoco_playground , https://github.com/mujocolab/mjlab ,
  https://github.com/google-deepmind/dm_control
- Menagerie: each model has its own license (BSD-3-Clause, Apache 2.0 or MIT for the models
  listed above). https://github.com/google-deepmind/mujoco_menagerie
- MolmoSpaces data: CC BY 4.0 and ODC-BY 1.0, with some non-commercial Objaverse assets that
  can be filtered out. https://github.com/allenai/molmospaces
- MuGS and DISCOVERSE: MIT. https://github.com/Renforce-Dynamics/MuGS and https://github.com/TATP-233/DISCOVERSE
- No license fee, registration or key is involved for any of these.

## 11. Does it run on the target machine?

Machine: Ubuntu 24.04, one RTX 4070 SUPER (12 GB), NVIDIA driver 580, Python 3.10 to 3.12 with
uv, no root, no Docker, no Conda, no ROS.

- Python: 3.11 and 3.12 are supported; 3.10 is not (4.x). https://pypi.org/simple/mujoco-core/
- Install: prebuilt wheels for Linux x86_64 tagged manylinux_2_27 / manylinux_2_28; the wheel
  bundles the MuJoCo library, so nothing is compiled and no system package is needed for
  physics. Ubuntu 24.04 ships a newer glibc than 2.28 (general knowledge, not from a fetched
  page). https://pypi.org/simple/mujoco-core/ and https://mujoco.readthedocs.io/en/latest/python.html
- `mujoco-core` depends only on numpy and "supports headless offscreen OpenGL".
  https://github.com/google-deepmind/mujoco/discussions/3773
- Headless rendering, classic renderer: set `MUJOCO_GL=egl` before importing mujoco for
  "hardware-accelerated offscreen on NVIDIA GPUs", or `MUJOCO_GL=osmesa` for CPU software
  rendering. https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md
- EGL needs the NVIDIA EGL vendor library and its registration file (`libEGL_nvidia`,
  `10_nvidia.json`), which come with the driver; user reports say failures are usually because
  these are missing (search summary). If they are absent, fixing that needs root. Not verified
  for this machine. https://basiclab.github.io/basic-docs/mujoco-egl-render and
  https://docs.pytorch.org/rl/main/reference/generated/knowledge_base/MUJOCO_INSTALLATION.html
- OSMesa needs the Mesa off-screen library on the system; whether it is present on this
  machine without root is not verified.
- The variable is read once at import; setting it after importing mujoco locks in the windowed
  backend (search summary). https://github.com/strands-labs/robots/issues/3954
- A bug where the EGL backend picked the wrong GPU under `CUDA_VISIBLE_DEVICES` was closed in
  October 2026 (not relevant with one GPU). https://github.com/google-deepmind/mujoco/issues/3245
- Headless rendering, Filament renderer: it "owns its own headless or windowed GPU context"
  and supports OpenGL and Vulkan, but no Linux headless setup steps are documented. One bug
  report ran it headless on Linux through software Vulkan. Whether it runs headless on this
  machine's NVIDIA driver without root is not verified.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/skills/rendering/SKILL.md and
  https://github.com/google-deepmind/mujoco/issues/3937
- Viewing without a display: Studio's web mode streams to a browser from a remote machine.
  https://github.com/google-deepmind/mujoco/discussions/3773
- MuJoCo Warp: default `warp-lang` wheels are built with CUDA Toolkit 13.4 and need "an NVIDIA
  R580-series or newer driver", a Turing-class or newer GPU, Python 3.11+, glibc 2.28+; only
  Python and NumPy are listed as run-time requirements (no separate CUDA install). Driver 580
  meets the stated minimum exactly; an RTX 40-series card is newer than Turing (general
  knowledge). https://nvidia.github.io/warp/v1.20/user_guide/compatibility.html
- Video memory: no minimum is published for the Warp renderer; MuGS reports 0.1 GB for one
  environment and about 22 GB only at 4,096 environments. https://github.com/Renforce-Dynamics/MuGS
- Docker, Conda, ROS: none is required by MuJoCo, MuJoCo Warp, mjlab or the Mini Pupper 4
  repository as read. DISCOVERSE offers Docker as optional.
- uv is the documented tool for MuJoCo Warp development, Playground, mjlab and the Mini Pupper
  repository. https://github.com/google-deepmind/mujoco_warp

Summary for this machine: physics, ray sensors and the classic renderer meet published
requirements on Python 3.11 or 3.12; headless EGL depends on driver files that should already
be present but was not tested; Filament headless and Python 3.10 are the two parts that do
not clearly meet requirements.

## 12. Pain points reported by users (2026)

- Churn: a release roughly every two weeks, with breaking changes in most of them, and exact
  reproducibility promised only within one version. https://github.com/google-deepmind/mujoco/releases
  and https://github.com/google-deepmind/mujoco/blob/main/doc/computation/index.rst
- New viewer and renderer still settling: Studio native viewer crash on Linux X11 in 4.0.1
  https://github.com/google-deepmind/mujoco/issues/3941 ; a user in the 4.0 announcement
  thread: "I've had some bugs getting the standalone studio working"
  https://github.com/google-deepmind/mujoco/discussions/3773 ; the Filament issues listed in 5.5.
- A 4.0.0 solver bug "caused slow convergence and divergence" and was fixed in 4.0.1 five days
  later. https://mujoco.readthedocs.io/en/latest/changelog.html
- Headless EGL setup problems are a recurring report across years (search summary).
  https://github.com/google-deepmind/mujoco/issues/2458 and https://github.com/google-deepmind/mujoco/discussions/1995
- Most-upvoted open requests include physically based rendering support, a mesh used only for
  display, a renderer API, glTF meshes, and GPU lidar.
  https://github.com/google-deepmind/mujoco/issues?q=is%3Aissue+is%3Aopen+sort%3Areactions-%2B1-desc
- Open request (December 14, 2026) for a batched CUDA offscreen color-and-depth renderer in
  core MuJoCo. https://github.com/google-deepmind/mujoco/issues/4125
- MJX-JAX: no mesh-mesh collision and mesh penetration are open bugs.
  https://github.com/google-deepmind/mujoco/issues?q=is%3Aissue+is%3Aopen+sort%3Areactions-%2B1-desc

## 13. Strengths and weaknesses against the nine needs

| Need | Strengths found | Weaknesses found |
|---|---|---|
| 1. Egocentric sensors | Color, metric depth, segmentation from body-mounted cameras; per-pixel ray depth sensor; multi-ray function for 2-D lidar; accelerometer | No lidar sensor type (open request); open bug in camera ray principal point; no lidar noise model |
| 2. Discrete actions, Python ticks | `mj_step` from Python; render on demand | No walking controller in core; user builds the action layer |
| 3. Repeatability | Physics documented as deterministic and bit-identical at any thread count | Only within one version and one architecture; nothing promised for rendered images; open Filament non-repeatability bug; GPU path non-deterministic by default |
| 4a. Indoor worlds | 230k synthetic multi-room MJCF scenes (MolmoSpaces); splat add-ons for real captures | Meshes collide as convex hulls, so scans need decomposition or hand-built collision; no ready scans of real buildings found; no glTF |
| 4b. Outdoor nature | Height fields; skybox, haze, fog; procedural drone "forest" scenes exist | No published realistic nature scenes; Infinigen nature not exportable; height-field contact cap; no water; no foliage system |
| 5. Movers and pushables | Mocap bodies, joints, articulated scene assets, human avatars in MolmoSpaces | No ready pedestrian, crowd or animal agents found |
| 6. Ground truth | Full state, ids, segmentation, ray hit ids, all outside the learner's view | Labels only as good as scene authoring; a raw scan is one object |
| 7. Speed | Fast CPU physics; faster rays in 4.2; GPU batch renderer | No published render speed; large-scene cost unknown |
| 8. Real robot path | URDF import; Go2, Go1, A1 in menagerie; official Mini Pupper 4 MuJoCo models | No Hiwonder model; menagerie Go2 has no sensors; hexapods are hobby models |
| 9. License | Apache 2.0 throughout; permissive asset licenses | Some Objaverse assets non-commercial |

## 14. Open items this check could not settle

- Whether classic-renderer images through EGL are bit-identical run to run on this GPU.
- Whether the Filament renderer runs headless on this machine without root.
- Frame rate at the project's image size, and step cost in a building-scale scene.
- Whether any real-building scan dataset has been packaged for MuJoCo.
- The full list of self-motion sensors (only the accelerometer was confirmed from a read page).
