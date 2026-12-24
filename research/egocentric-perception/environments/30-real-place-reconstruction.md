# Turning a real place into a simulator: scanning, Gaussian splats, and published digital twins (state on 2026-12-15)

## What the author should know from this angle

A real room can become a closed-loop simulator in two ways with opposite strengths. A textured triangle mesh
(from a lidar phone scan or a published scan dataset) gives colour, exact depth, lidar rays and collision
from one file, but the colour image looks like a blurry scan. A 3-D Gaussian splat (a cloud of millions of
coloured semi-transparent blobs fitted to photographs) gives a near-photographic colour image, but it is only
a picture: every project checked here still needs a separate mesh or a hand-drawn walkable area for
collision, depth from a splat has no true surface behind it, nothing inside the splat can be pushed, and no
splat project documents byte-identical rendering. In every route a scan is a frozen moment, so the only
change the learner sees is change caused by its own motion until simulated objects (rigid bodies, doors,
scripted people) are added on top. The routes that look runnable on this workstation without root are a mesh
inside Habitat-Sim (archived in October 2026) or MuJoCo (maintained, installed with pip), and for splats
MuJoCo Warp (pip, new in 2026) or Habitat-GS (active research code); NVIDIA Isaac Sim's neural
reconstruction route is the most polished but asks for 16 GB of video memory and a newer graphics driver than
this machine has. A first tick needs no hardware if it starts from a published real-building mesh (Replica
needs no application), while the author's own home additionally needs an iPhone Pro or iPad Pro with lidar,
or the robot's own sensors, plus clean-up work estimated at half a day to three days depending on the host.

Terms used below, defined once:
- "Mesh": a surface made of triangles, usually with a photo texture.
- "Splat": a 3-D Gaussian splatting scene, stored as a .ply or .spz file.
- "Navmesh": a precomputed map of where an agent of a given size can stand and walk.
- "Floating sensor": an agent that is only a camera or lidar moved kinematically through the scene, with no
  simulated legs.
- "Closed loop": the learner's action changes what it sees next. "Open loop": a recording is replayed.

Facts about this workstation that decide several verdicts (checked locally today, not from the web):
- GPU is an RTX 4070 SUPER reporting 12282 MiB, driver 580.178.04.
- The CUDA 12.8 toolkit with the nvcc compiler is present at /usr/local/cuda, so projects that compile CUDA
  code on first use can do so.
- NVIDIA EGL runtime libraries are present (headless GPU rendering is possible), but the OpenGL, EGL, X11 and
  JPEG development headers are NOT installed (/usr/include/EGL/egl.h, GL/gl.h, X11/Xlib.h, jpeglib.h are
  absent). Anything that must be compiled against those headers cannot be built without root unless the
  headers come from a user-space Conda-style environment.
- No conda or micromamba is installed. Both can be installed in the home directory without root, but that is
  a new tool on the machine and is flagged wherever a candidate needs it.

---

## Part A. Capturing a real place

### A1. Lidar phone or tablet (the equipment every app below assumes)

- Apple's support pages list the lidar-equipped devices as the iPhone Pro models from iPhone 12 Pro onward and
  iPad Pro models from the 11-inch 2nd generation and 12.9-inch 4th generation onward. Standard (non-Pro)
  iPhones have no lidar. (https://support.apple.com/en-gb/guide/ipad/aside/ipad8a95fdc0/ipados ,
  https://support.apple.com/es-lamr/guide/iphone/aside/iphc07537a89/ios ,
  https://help.roomsketcher.com/hc/en-us/articles/29949063142045)
- Without lidar, the same apps fall back to photo-only reconstruction, which works on Android too but gives
  less reliable geometry and scale. (https://poly.cam/pricing , https://nianticspatial.com/products/scaniverse)
- Confidence: high for the device list up to iPhone 16 Pro; the iPhone 17 Pro was not confirmed.

### A2. Polycam (commercial phone scanning app)

- What it is: a phone app with a lidar "Space" mode that produces a textured mesh, plus photo and Gaussian
  splat modes. (https://poly.cam/pricing)
- How it models the real world: it is a direct scan of the real room.
- Export and price: the free plan exports glTF only; the Basic plan (150 US dollars a year or 30 a month)
  adds OBJ, FBX, DAE, USDZ, STL and PLY and unlimited captures with and without lidar; Business is listed at
  300 to 400 dollars a year per user. (https://poly.cam/pricing)
- A developer "raw data" export (mesh as raw.glb, keyframes, depth maps, confidence maps) exists on iOS and is
  what the GaussGym project (section B7) consumes; GaussGym's own instructions warn that exporting raw data
  "may require the upgraded version of the app".
  (https://raw.githubusercontent.com/escontra/gauss_gym/main/README.md)
- What you get for a simulator: one textured mesh. Depth, lidar and collision all come from that mesh once it
  is loaded in a mesh simulator. Nothing in it moves.
- Processing happens in the vendor's cloud for some modes; the scan of the author's home is uploaded. Not
  verified which modes are on-device.
- Confidence: medium. The Polycam help-centre page on export formats returned HTTP 403, so the format list is
  from the pricing page and search snippets.

### A3. Scaniverse (free phone scanning app, now from Niantic Spatial)

- What it is: a capture app for web, iOS and Android that produces meshes and Gaussian splats.
  (https://nianticspatial.com/products/scaniverse)
- Exports: splats as SPZ or PLY, meshes as GLB or USDZ. OBJ appears only in older listings.
  (https://nianticspatial.com/products/scaniverse ,
  https://community.scaniverse.com/t/which-formats-can-scaniverse-export-to/50)
- The App Store listing describes it as free with unlimited on-device splat capture.
  (https://apps.apple.com/us/app/-/id1541433223)
- What you get: a GLB mesh that Habitat-Sim can load directly, and a .ply splat that MuJoCo Warp, Habitat-GS,
  Genesis Nyx and gsplat can load. This is the cheapest way to get both representations of the same room.
- Confidence: medium. Price and on-device processing are from the App Store listing via search, not from a
  page fetched directly.

### A4. RTAB-Map (free open-source scanning app and mapping library)

- What it is: an open-source simultaneous localisation and mapping library with an iPhone and iPad app. The
  app uses Apple's ARKit for odometry and does loop closure on the device.
  (https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365)
- Requirements and price: free; 3-D reconstruction requires a lidar device.
  (https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365)
- Exports: PLY, LAS, LAZ and OBJ (textured mesh), plus RTAB-Map's own database format that the desktop
  program and the ROS package read. (https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365)
- Privacy: the developer's App Store label says no data is collected.
  (https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365)
- Maintenance: active. Library release 0.24.2 was published 2026-10-25 and the repository was pushed to on
  2026-12-14. Licence is a BSD-style three-clause text. (https://github.com/introlab/rtabmap/releases/tag/0.24.2 ,
  https://raw.githubusercontent.com/introlab/rtabmap/master/LICENSE)
- Path to the robot: the same library has a ROS 2 package (rtabmap_ros 0.23.13 on the ROS index), so the
  Hiwonder ROSpider's own 2-D lidar and depth camera could scan the home with no phone at all. That runs on
  the robot's ROS 2 installation, not on this workstation. (https://index.ros.org/r/rtabmap_ros/)
- Obstacle on this workstation: the 0.24.2 release page offers Windows and macOS binaries and source builds;
  no Linux binary that runs without root was found. Mesh export would be done in the phone app or on another
  machine. (https://github.com/introlab/rtabmap/releases/tag/0.24.2)
- Confidence: high for the app facts; low for the robot-as-scanner route, which was not tested or traced
  through Hiwonder's software.

### A5. Matterport capture (commercial, cloud processed)

- What it is: a capture app and cloud service; the same company's scans are the source of the HM3D dataset
  (section C1). The app listing says models can be exported as E57, OBJ and XYZ.
  (https://apps.apple.com/app/id701086043)
- Cost: third-party resellers quote the mesh download bundle ("MatterPak": OBJ mesh, coloured point cloud,
  floor plan) at about 100 US dollars per space and the E57 point cloud at about 150, on top of a hosting
  subscription. (https://www.thefuture3d.com/services/matterpak ,
  https://www.thefuture3d.com/blog/matterport-pricing-guide-2026/)
- iPhone lidar capture has been supported since version 4.1 of the capture app.
  (https://matterport.com/en-GB/blog/matterport-iphone-lidar-support-here)
- Verdict: no advantage over the free apps for one home; listed so the option is closed with a reason.
- Confidence: low on prices (resellers, not Matterport's own price list).

---

## Part B. Simulators that can host the captured place

### B1. A scanned mesh inside Habitat-Sim (Meta's indoor navigation simulator)

- What it is: a Python-callable C++ library that loads a scanned building mesh and renders colour, depth and
  semantic images for an agent. (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
- How it models the real world: it was built for scans of real buildings and lists built-in support for the
  HM3D, Matterport3D, Gibson and Replica scan datasets.
  (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
- Sensors: colour, depth and semantic cameras; the agent pose is available to the caller, so it can be kept
  on the scoring side. The official tutorial builds exactly that configuration.
  (https://github.com/facebookresearch/habitat-sim/blob/main/examples/tutorials/notebooks/ECCV_2020_Navigation.ipynb)
- Actions: the default action space is three discrete actions, move_forward, turn_left and turn_right, with
  the step length and turn angle set in configuration; one call to sim.step(action) returns the next
  observation. More actions can be registered.
  (https://github.com/facebookresearch/habitat-sim/blob/main/examples/tutorials/notebooks/ECCV_2020_Navigation.ipynb)
- Collision: a navmesh is computed from the loaded mesh with sim.recompute_navmesh, with agent height and
  radius as parameters (the radius default is 0.1 m, so a small robot is expressible).
  (https://github.com/facebookresearch/habitat-sim/blob/main/examples/tutorials/notebooks/ECCV_2020_Navigation.ipynb)
- Dynamic content: the scan itself is static. Rigid objects and URDF-described articulated objects can be
  added and simulated with the Bullet physics engine; the README names URDF quadrupeds as supported.
  (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
- Tick cost: the README reports several thousand frames per second for a Matterport3D scene on one thread,
  and over 8,000 steps per second for a robot with a 128 by 128 colour-plus-depth render and physics.
  (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
- Maintenance: ARCHIVED. GitHub shows "This repository was archived by the owner on Oct 26, 2026. It is now
  read-only." The README says development by Meta's teams stopped after version 0.3.4. The last tagged GitHub
  release is v0.3.3, published 2026-02-12. Licence is MIT.
  (https://github.com/facebookresearch/habitat-sim ,
  https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md)
- Runs on this machine: with a caveat. The documented install routes are prebuilt Conda packages or a source
  build that needs development headers installed with "sudo apt-get install" (libjpeg-dev, libglm-dev,
  libegl1-mesa-dev, xorg-dev, freeglut3-dev). Those headers are absent here and root is not available, so the
  source build is blocked. The practical route is a user-space micromamba or Miniconda install of the Conda
  package, which is a new tool on the machine. There is no official pip wheel; an unofficial experimental
  one exists on PyPI. (https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/BUILD_FROM_SOURCE.md ,
  https://pypi.org/project/habitat-sim-uv-wheels-experimental/)
- Lidar: no lidar sensor was found in the documentation read; a 2-D lidar would have to be derived from a
  depth render or equirectangular depth. Not verified.
- Manual work before a first tick with the author's home (my estimate, not a measured figure): export a GLB
  from the scanning app, fix the up-axis and scale, write a small scene configuration, compute the navmesh.
  About half a day once the simulator is installed.
- Confidence: high on status and interface; medium on the Conda route working on Ubuntu 24.04 (not tried);
  reproducibility of renders was not found documented.

### B2. A scanned mesh inside MuJoCo (DeepMind's physics engine), CPU path

- What it is: a physics engine distributed as a Python package, stepped one tick at a time in process.
  Latest release 4.1.0 on 2026-12-01; 4.0.0 on 2026-11-06. (https://github.com/google-deepmind/mujoco/releases)
- How it models the real world: not at all by itself; it is a host for a mesh the author supplies.
- Sensors: camera colour and depth output, and ray casting against scene geometry with mj_multiRay (many rays
  from one point, returning distance, hit object and normal), which is the building block for a 360-degree
  2-D lidar. (https://mujoco.readthedocs.io/en/stable/APIreference/APIfunctions.html)
- Collision is the catch. MuJoCo's documentation says meshes may be non-convex for rendering but "For
  collision purposes however they are replaced with their convex hulls", so a whole-room scan must be split
  into convex pieces first (the documentation names the CoACD tool), or walls and floor must be re-modelled
  as boxes. (https://mujoco.readthedocs.io/en/stable/computation/index.html)
- Textures are the second catch. The obj2mjcf converter's notes say MuJoCo accepts one material per mesh and
  no OBJ groups, so a multi-texture phone scan must be split per material. (https://github.com/kevinzakka/obj2mjcf)
- Dynamic content: this is where MuJoCo is strongest. Pushable bodies, hinged doors and a legged robot body
  are ordinary model elements, simulated by the same engine.
- Reproducibility: the CPU engine is described by downstream projects as reproducible; MuJoCo's own statement
  was not located today. (https://isaac-sim.github.io/IsaacLab/main/source/how-to/reproducibility.html)
- Runs on this machine: expected yes. It is a pip install with no root, and the EGL runtime for headless
  rendering is present. The Python versions accepted by release 4.1.0 were not checked (its GPU sibling in
  section B3 needs Python 3.11 or newer, so Python 3.12 is the safe choice).
- Manual work before a first tick with the author's home (my estimate): one to three days, most of it convex
  decomposition and texture splitting. For a floating sensor that only needs ray distances, collision can be
  skipped and replaced by a minimum-distance check, which removes most of that work.
- Confidence: high on the collision rule and release dates; medium on the amount of manual work.

### B3. MuJoCo Warp with Gaussian splat rendering (new in 2026)

- What it is: the GPU version of MuJoCo, built by Google DeepMind and NVIDIA, installed with
  "pip install mujoco-warp". Version 4.1.0 was released 2026-12-01; Python 3.11 or newer; Apache-2.0.
  (https://pypi.org/project/mujoco-warp/)
- Its batch renderer lists "Gaussian splat rendering" among its features, next to textured meshes, lighting
  and shadows. (https://pypi.org/project/mujoco-warp/)
- How the splat is used: the documentation says it "supports rendering 3D Gaussian Splatting (3DGS) scenes
  composited with simulated physical MuJoCo objects"; standard .ply splat files load through a helper; splats
  behind a physical object are hidden and splats in front are blended over it. Colour and depth are read with
  get_rgb and get_depth. (https://mujoco.readthedocs.io/en/latest/mjwarp/index.html)
- Stated limits: view-dependent colour (spherical harmonics above degree zero) is not supported, so a splat
  looks flatter than in its native viewer; each ray accumulates at most 32 splat hits; the renderer is
  described as high throughput and low fidelity. (https://mujoco.readthedocs.io/en/latest/mjwarp/index.html)
- Collision: the splat has none. A MuJoCo collision model of the same room must be supplied and aligned,
  with the convex-piece rule from section B2.
- Dynamic content: simulated MuJoCo objects (pushable boxes, doors, the robot) render in front of and behind
  the splat correctly. Things already inside the scan cannot move.
- Reproducibility: a long-standing request for deterministic GPU results was closed as completed on
  2026-11-25 with the maintainer's note that "deterministic gpu support should be complete". The render
  documentation still describes a deterministic=True option rather than a default. Byte-identical splat
  renders were not confirmed. (https://github.com/google-deepmind/mujoco_warp/issues/562 ,
  https://mujoco.readthedocs.io/en/latest/mjwarp/index.html)
- Runs on this machine: expected yes (pip, NVIDIA GPU, no root). Video memory need not stated.
- Maintenance: active, released two weeks ago.
- Confidence: medium. The feature is documented by the maintainers but is months old; whether depth includes
  the splat or only the solid geometry was not established.

### B4. Habitat-GS (Habitat-Sim extended with Gaussian splats and moving human avatars)

- What it is: an extension of Habitat-Sim from Zhejiang University, accepted at ECCV 2026, that keeps
  Habitat's interface and adds splat rendering and animated Gaussian human avatars.
  (https://github.com/zju3dv/habitat-gs , https://arxiv.org/abs/2604.12626)
- How it models the real world: partly. The released scene set mixes splats reconstructed from real places
  with InteriorGS scenes, which are artist-made synthetic interiors; the paper gives the ratio as four
  synthetic to one real, the repository as 64 InteriorGS plus 65 self-reconstructed.
  (https://arxiv.org/html/2604.12626v2 , https://github.com/zju3dv/habitat-gs ,
  https://huggingface.co/datasets/spatialverse/interiorgs)
- The author's own splat loads if the file is named .gs.ply or .3dgs.ply and listed in a Habitat scene
  configuration. (https://github.com/zju3dv/habitat-gs)
- Sensors: colour and depth through Habitat's sensor interface. The rasteriser writes colour and depth; the
  paper states that splat depth is unsuitable for collision detection. (https://arxiv.org/html/2604.12626v2)
- Actions: discrete move_forward, turn_left, turn_right, stop (and look_up, look_down in one task).
  (https://github.com/zju3dv/habitat-gs)
- Collision: by navmesh only. For a new scene the walkable area is drawn by hand in a browser tool and baked;
  a mesh is used only if the optional physics build is enabled. (https://github.com/zju3dv/habitat-gs)
- Dynamic content: human avatars that walk precomputed paths and block the agent through capsule-shaped
  obstacles. They are a real source of self-moving content, but the paper says they follow pre-synthesised
  trajectories and do not react to the agent, and that pushing or manipulating splat objects is future work.
  (https://arxiv.org/html/2604.12626v2)
- Tick cost and memory (authors' table, RTX 4090, 256 by 256): 159 frames per second and 3.3 GB at 300
  thousand Gaussians, 44.5 frames per second and 4.4 GB at 7 million; with a 2-million-Gaussian scene, 94
  frames per second with no avatars and 38 with five (5.5 GB). All of this fits in 12 GB.
  (https://arxiv.org/html/2604.12626v2)
- Runs on this machine: with the same caveat as Habitat-Sim plus a CUDA source build. The instructions use a
  Conda environment with Python 3.12 and build from source with HABITAT_WITH_CUDA=ON. The CUDA toolkit is
  present here; the missing graphics headers would have to come from the Conda environment. Not tried.
  (https://github.com/zju3dv/habitat-gs)
- Licence: a custom "Project Registration License". Academic research, education and personal use are free
  without registration; use by a company or organisation as part of a project requires submitting a
  registration form with a name and email. The author should read it before use.
  (https://raw.githubusercontent.com/zju3dv/habitat-gs/main/LICENSE)
- Maintenance: active (last push 2026-12-12), small team, no tagged releases, built on a simulator whose
  upstream was archived in October 2026.
- Reproducibility: not addressed by the paper or the repository.
- Confidence: medium. Nothing was run; the real-versus-synthetic split of the scene set is reported
  inconsistently by its authors.

### B5. Genesis World with the Nyx renderer (general robot simulator with a splat-capable renderer)

- What it is: an open-source Python physics simulator (Apache-2.0, "pip install genesis-world", Python 3.12
  to 3.14) with a separate renderer plug-in called Nyx that can draw Gaussian splats. Version 1.0 was
  announced in May 2026; documentation exists for 1.2.1. (https://github.com/Genesis-Embodied-AI/genesis-world ,
  https://genesis-world.readthedocs.io/en/latest/user_guide/rendering/nyx_renderer.html)
- How the splat is used: a .ply or .spz file is attached to a Nyx camera as a "light field" and drawn each
  step together with simulated objects. The documentation says the splat is loaded once when the scene is
  built and cannot be replaced or moved at run time.
  (https://genesis-embodied-ai.github.io/genesis-nyx/latest/user_guide/advanced/splats.html)
- Collision: none from the splat. A search summary of the Genesis and Nyx documentation quotes that splats
  "never enter the rigid / FEM / MPM solvers, never collide"; the exact page was not opened, so treat the
  wording as second-hand. A collision mesh must be added separately.
  (https://genesis-world.readthedocs.io/en/v1.2.1/user_guide/getting_started/nyx_renderer.html ,
  https://genesis-embodied-ai.github.io/genesis-nyx/latest/user_guide/supported_features.html)
- Sensors: the simulator lists depth camera, lidar and IMU sensors, and imports URDF and MJCF robots. Whether
  the depth camera or the lidar "see" the splat is not documented; the documented Nyx output is colour.
  (https://github.com/Genesis-Embodied-AI/genesis-world ,
  https://genesis-world.readthedocs.io/en/latest/user_guide/rendering/nyx_renderer.html)
- Runs on this machine: unknown. Nyx is described as a GPU path tracer; its GPU, driver and headless
  requirements and its licence (open or binary-only) are not stated on the pages read.
- Maintenance: active, large project (about 30 thousand GitHub stars).
- Confidence: low to medium. A promising pip-only host, but the pieces that matter here (depth from splats,
  determinism, video memory) are undocumented.

### B6. NVIDIA Isaac Sim neural reconstruction ("NuRec") with the 3DGRUT trainer

- What it is: Isaac Sim (NVIDIA's robot simulator, version 6.2.0 current) renders Gaussian-splat scenes
  stored in the USD scene format alongside ordinary geometry; the open-source 3DGRUT project trains the
  splats and exports them. (https://docs.isaacsim.omniverse.nvidia.com/6.2.0/assets/usd_assets_nurec.html ,
  https://github.com/nv-tlabs/3dgrut)
- How it models the real world: reconstructions of real places from camera or lidar captures. NVIDIA
  publishes sample scenes captured by a wheeled robot with four stereo cameras, by hand-held stereo rigs and
  by an iPhone; some include a collision mesh and an occupancy map. The set is about 101 GB, licensed
  CC-BY-4.0, and requires a Hugging Face login and acceptance of access conditions; latest version dated
  2026-10-09. (https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-NuRec)
- Capturing your own: 3DGRUT trains from a set of posed photographs in COLMAP format (COLMAP is a
  free structure-from-motion program) and also reads ScanNet++; it exports USD for Isaac Sim. It is
  Apache-2.0, was pushed to on 2026-12-14, and installs through uv scripts that can download a local CUDA
  toolkit. (https://github.com/nv-tlabs/3dgrut)
- Collision: not part of the splat. NVIDIA's own tutorial for bringing a splat world into Isaac Sim places a
  separate collider mesh under the splat, aligns it by hand and hides it.
  (https://developer.nvidia.com/blog/simulate-robotic-environments-faster-with-nvidia-isaac-sim-and-world-labs-marble)
- Sensors: the renderer has settings for accumulated depth of Gaussians, so a depth image is available;
  whether the ray-traced lidar sensor sees splats is not documented on the pages read.
  (https://docs.isaacsim.omniverse.nvidia.com/6.2.0/assets/usd_assets_nurec.html)
- Robots: an Isaac Lab tutorial trains a wheeled robot and a humanoid to navigate inside these scenes; no
  legged-robot example was found. That tutorial's deployment path uses ROS 2.
  (https://isaac-sim.github.io/IsaacLab/develop/source/policy_deployment/03_compass_with_NuRec/compass_navigation_policy_with_NuRec.html)
- Runs on this machine: NOT within the stated requirements. Minimum GPU is an RTX 4080 with 16 GB of video
  memory and Linux driver 595.58.03; this machine has 12 GB and driver 580.178.04, and the driver cannot be
  upgraded without root. Ubuntu 24.04 is supported and a pip install exists (Python 3.12, glibc 2.35 or
  newer, licence agreement to accept). (https://docs.isaacsim.omniverse.nvidia.com/6.2.0/installation/requirements.html ,
  https://docs.isaacsim.omniverse.nvidia.com/6.2.0/installation/install_python.html)
- Maintenance: active and commercial-grade, but the file format is moving: 3DGRUT's README says the NuRec
  USDZ format will be deprecated in favour of the newer ParticleField form. (https://github.com/nv-tlabs/3dgrut)
- A related shortcut that does NOT model a real place: World Labs "Marble" generates a splat plus a collider
  mesh from text or a few images and NVIDIA documents loading it into Isaac Sim. It is an invented world,
  and export needs a paid plan.
  (https://developer.nvidia.com/blog/simulate-robotic-environments-faster-with-nvidia-isaac-sim-and-world-labs-marble)
- Confidence: high on requirements; medium on everything about behaviour, since nothing could be run.

### B7. GaussGym (legged-robot training on splat scenes, built on Isaac Gym)

- What it is: research code (paper October 2025) that renders Gaussian splats inside NVIDIA's Isaac Gym
  physics simulator so that quadrupeds and humanoids can be trained from camera images at very high speed.
  (https://arxiv.org/abs/2510.15352 , https://github.com/escontra/gauss_gym)
- How it models the real world: scenes come from iPhone scans, from the ARKitScenes and GrandTour real-world
  datasets, and also from generated video, about 2,500 scenes in total. (https://escontrela.me/gauss_gym/ ,
  https://arxiv.org/pdf/2510.15352)
- It is the only project found with a written recipe for "scan your own room with a phone and walk a legged
  robot in it": capture with Polycam in lidar mode, export raw data and glTF, train the splat, generate
  collision meshes, pass the folder as a scene.
  (https://raw.githubusercontent.com/escontra/gauss_gym/main/README.md)
- Collision geometry does come with it: the pipeline estimates camera poses and point clouds, then builds
  collision meshes from them automatically. (https://escontrela.me/gauss_gym/)
- Sensors: colour and per-pixel depth, plus terrain height maps. No lidar. (https://escontrela.me/gauss_gym/)
- Robots: Unitree A1 and Go1, ANYmal C and a humanoid; only two were verified on hardware.
  (https://github.com/escontra/gauss_gym)
- Dynamic content: none described.
- Tick cost: the authors claim more than 100,000 simulation steps per second on consumer GPUs, summed over
  thousands of parallel copies. (https://arxiv.org/abs/2510.15352)
- Maintenance: research code that stopped moving. Seven commits; last push 2025-10-30; multi-GPU training
  and pretrained policies still unchecked on its to-do list. (https://github.com/escontra/gauss_gym)
- Runs on this machine: doubtful. Its setup script installs Miniconda into the home directory (no root) and
  downloads Isaac Gym Preview 4, which NVIDIA marks as deprecated legacy software that is no longer
  supported and whose documented platforms are Ubuntu 18.04 and 20.04 with Python 3.6 to 3.8.
  (https://raw.githubusercontent.com/escontra/gauss_gym/main/setup_dev.sh , https://developer.nvidia.com/isaac-gym ,
  https://developer.nvidia.com/isaac-gym/download)
- Fit to this project: poor. It is built for reinforcement learning of joint-level gaits over thousands of
  parallel worlds, the opposite of one long single-agent run with a discrete action alphabet.
- Confidence: high on status; untested on Ubuntu 24.04.

### B8. Build-it-yourself floating sensor: a mesh ray caster, optionally a splat rasteriser

This is the smallest thing that satisfies the harness and is listed because every heavier option above
reduces to it once legs are left out.

- Mesh ray casting: the Open3D library's RaycastingScene takes triangle meshes, generates pinhole-camera
  rays, and returns hit distance, hit triangle and surface normal per ray. A depth image is one call; a
  360-degree 2-D lidar is one ring of rays. (https://www.open3d.org/docs/release/tutorial/geometry/ray_casting.html)
- Splat rasterising: the gsplat library (Apache-2.0, active, last push 2026-12-03) renders a trained splat to
  colour, to depth (accumulated or opacity-normalised "expected" depth) and, in its current development
  documentation, through a spinning-lidar camera model. (https://docs.gsplat.studio/main/apis/rasterization.html ,
  https://raw.githubusercontent.com/nerfstudio-project/gsplat/main/README.md)
- gsplat installs with pip and compiles its CUDA code on first use; the CUDA toolkit needed for that is
  present on this workstation. (https://raw.githubusercontent.com/nerfstudio-project/gsplat/main/README.md)
- What it lacks: physics, pushable objects, a robot body. Moving objects would be extra meshes moved by
  script. No path to a URDF robot except by later moving the same assets into MuJoCo.
- Reproducibility: CPU ray casting of a fixed mesh is the most likely of all routes to be byte-identical,
  but this was not verified. GPU splat rasterisation makes no such promise.
- Confidence: medium; the library facts are from their documentation, the suitability judgement is mine.

### B9. VR-Robo (legged robot in a splat scene through Isaac Lab)

- What it is: research code for a quadruped navigating from colour images in splat-reconstructed rooms, with
  mesh-based physics and movable cones as targets. Published in IEEE Robotics and Automation Letters, 2025.
  (https://vr-robo.github.io , https://arxiv.org/abs/2502.01536)
- Code is released under MIT (real-to-sim and training code, June 2025), split into a renderer server and an
  Isaac Lab project in two separate Conda environments that talk to each other.
  (https://github.com/zst1406217/VR-Robo)
- Runs on this machine: unlikely, because it depends on Isaac Sim (see B6 for the video memory and driver
  gap) and on a two-process design that works against synchronous single-process stepping.
- Sensors: colour only. Confidence: medium; versions and last commit date were not established.

### B10. DISCOVERSE (MuJoCo physics with splat rendering, mainly for robot arms)

- What it is: an MIT-licensed framework combining MuJoCo scene files with Gaussian-splat rendering, accepted
  at IROS 2025; it has colour, depth, point-cloud and an optional GPU lidar simulation.
  (https://github.com/TATP-233/DISCOVERSE)
- Robots are arms and a few wheeled bases; no legged robot is listed. Real scenes are imported as splat .ply
  files plus meshes prepared by a separate pipeline. Latest dated feature note is February 2025.
  (https://github.com/TATP-233/DISCOVERSE)
- Verdict: superseded for this purpose by MuJoCo Warp's built-in splat rendering (B3), which is maintained by
  MuJoCo's own developers. Confidence: medium.

### B11. SplatSim (robot-arm manipulation rendered with splats)

- Research code from an ICRA 2025 paper: PyBullet physics, colour images only, a UR5 arm; no licence file
  detected; last push 2025-09-04. Not a navigation tool and no depth or lidar.
  (https://github.com/qureshinomaan/SplatSim)
- Verdict: unsuitable (arm only, colour only). Confidence: high.

### B12. LucidSim (quadruped parkour with images from a generative model)

- Research code from a CoRL 2024 paper: MuJoCo physics, with camera images produced by a generative image
  model conditioned on the simulator's geometry. Environments are simulated obstacle courses, not
  reconstructions. MIT licence; five commits; last push 2024-11-15; training code not included.
  (https://github.com/lucidsim/lucidsim)
- Verdict: unsuitable. It does not model a real place, generated images are not reproducible evidence of a
  world, and it is unmaintained. Confidence: high.

### B13. RoboGSim (robot-arm simulator with splats on Isaac Sim)

- A paper (November 2024, revised August 2025) and project page describing a splat-based digital twin of a
  robot arm workspace built in Isaac Sim, with colour and depth rendering. No code repository was found; the
  project page's "Github" button points back to the project page.
  (https://arxiv.org/abs/2411.11839 , https://robogsim.github.io)
- Verdict: unsuitable (no code, arm only). Confidence: medium that no code exists.

### B14. Vid2Sim (monocular video to a navigable scene, hosted in Unity)

- Research code from a CVPR 2025 paper that turns a 15-second web video of a street into a navigable
  environment, distributed as Unity game-engine builds; last push 2025-09-17; no licence shown.
  (https://github.com/Vid2Sim/Vid2Sim)
- Verdict: unsuitable. The host is a separate game-engine application rather than a Python library, the
  scenes are short outdoor clips, and depth or lidar output is not documented. Confidence: medium.

### B15. NeRF2Real (the 2022 original of the idea)

- A DeepMind paper (ICRA 2023) that scanned a room with a phone video, fitted a neural radiance field, took
  visuals and contact geometry from it, and trained a small humanoid to walk and push a ball in MuJoCo.
  (https://arxiv.org/abs/2210.04932 , https://sites.google.com/view/nerf2real/home)
- No code release was found. (https://paperswithcode.com/paper/nerf2real-sim2real-transfer-of-vision-guided)
- Verdict: proof that the route works for a small legged robot, not a tool. Confidence: medium.

### B16. Other 2026 research simulators seen, each with the reason it is not the first choice

- NavGSim (ICRA 2026): splat-based large-scene navigation, Apache-2.0, last push 2026-03-07, 27 stars.
  Colour only; collision from an occupancy map sliced out of the splat; no physics engine and no robot
  interface documented. (https://github.com/2003jiahang/NavGSim/blob/main/README.md)
- ReaDy-Go (arXiv February 2026): a reconstructed static splat scene with animated human splat avatars as
  moving obstacles. Code is released under MIT but has three commits, targets Ubuntu 20.04 and CUDA 11.8,
  and outputs colour only. (https://github.com/syeon-yoo/ready-go , https://arxiv.org/abs/2602.11575)
- GS-Playground (Robotics: Science and Systems, July 2026): a parallel physics engine with a batched splat
  renderer and an automated real-to-sim workflow, claiming about 10,000 frames per second at 640 by 480. No
  repository link was on the proceedings page; the authors say they will open-source it.
  (https://roboticsproceedings.org/rss22/p093.html)
- Image2Sim (arXiv July 2026): a generative neural simulator built from posed colour-plus-depth sequences,
  about 20 thousand scenes; no code link on the abstract page. (https://arxiv.org/abs/2607.05765)

---

## Part C. Published digital twins of real places

### C1. HM3D (Habitat-Matterport 3D)

- What it is: 1,000 scans of real residential, commercial and civic buildings, designed for Habitat-Sim.
  (https://aihabitat.org/datasets/hm3d/)
- How it models the real world: scans of real buildings made with Matterport cameras.
- What it gives a simulator: building-scale textured meshes, so colour, depth and collision come together in
  Habitat-Sim. Everything is static.
- Access: free for academic, non-commercial research, but gated. Matterport's academic licence requires the
  user to give a name, an email address and an academic institution, and restricts redistribution and
  derived data. This is a decision for the author, not something to be done on the author's behalf.
  (https://aihabitat.org/datasets/hm3d/ ,
  https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data)
- Confidence: high on content, medium on the current access procedure (the dataset page is dated 2023).

### C2. Replica, and its interactive remake ReplicaCAD

- Replica is 18 highly photo-realistic reconstructions of real indoor spaces at room and building scale,
  each with a dense mesh, high-dynamic-range textures, semantic labels and mirror and glass surfaces, and is
  natively compatible with Habitat. (https://arxiv.org/abs/1906.05797 ,
  https://github.com/facebookresearch/Replica-Dataset)
- Access: a download script with no registration step. The terms allow use only for non-commercial or
  not-for-profit research and education. (https://github.com/facebookresearch/Replica-Dataset ,
  https://raw.githubusercontent.com/facebookresearch/Replica-Dataset/main/LICENSE)
- Status: stable and old. Release v1.0 is from 2019; last push 2024-07-22.
- ReplicaCAD is an artist-made recreation of one Replica apartment (not the scan itself) with doors, drawers
  and cabinets that open, described as URDF articulated objects, in 84 downloadable furniture arrangements,
  under CC BY 4.0. It is the quickest source of things that respond to the agent, at the cost of being
  hand-modelled. (https://aihabitat.org/datasets/replica_cad/)
- Verdict: Replica is the fastest zero-paperwork way to a first tick in a real scanned place.
- Confidence: high.

### C3. ScanNet++

- What it is: 1,006 real indoor scenes, each captured three ways: a sub-millimetre laser scan, 33-megapixel
  camera photographs, and an iPhone colour-plus-lidar video. (https://scannetpp.mlsg.cit.tum.de/scannetpp/ ,
  https://scannetpp.mlsg.cit.tum.de/scannetpp/documentation)
- Per scene: laser-scan mesh and point cloud with semantic labels; photographs with camera poses in COLMAP
  and Nerfstudio formats; the iPhone video at 60 frames per second with lidar depth at 256 by 192, ARKit
  poses and IMU data. (https://scannetpp.mlsg.cit.tum.de/scannetpp/documentation)
- Two uses: the meshes load into a mesh simulator; the iPhone streams are a recorded egocentric dataset with
  self-motion logged; the photographs are ready input for training splats (3DGRUT reads this dataset).
  (https://github.com/nv-tlabs/3dgrut)
- Access: gated. Create an account, submit an application, wait for approval, receive a personal download
  token. Terms allow non-commercial research and education only.
  (https://scannetpp.mlsg.cit.tum.de/scannetpp/ ,
  https://scannetpp.mlsg.cit.tum.de/scannetpp/static/scannetpp-terms-of-use.pdf)
- Size: the default download is 1.5 TB, more than the 902 GB free here; meshes and semantics alone are
  132 GB. (https://scannetpp.mlsg.cit.tum.de/scannetpp/documentation)
- Latest update 2025-10-30. Everything is static.
- Confidence: high.

### C4. ARKitScenes (Apple)

- What it is: 5,047 iPad Pro lidar captures of 1,661 real rooms, with camera poses, a surface reconstruction
  per scene, hand-labelled 3-D furniture boxes, and high-resolution depth from a stationary laser scanner
  for a subset. (https://github.com/apple/ARKitScenes)
- Uses: a large recorded egocentric colour-plus-depth dataset with poses, and a source of real room meshes;
  GaussGym (B7) turns these captures into splat scenes. (https://escontrela.me/gauss_gym/)
- Access: a download script in the repository; no application step was seen. The licence grants
  non-commercial use, with a separate commercial clause for organisations below a very large user count.
  (https://github.com/apple/ARKitScenes , https://raw.githubusercontent.com/apple/ARKitScenes/main/LICENSE)
- Everything is static; the camera is hand-held at adult height, not at robot height.
- Confidence: high on content and licence text; IMU availability not confirmed.

### C5. Aria Digital Twin (Meta)

- What it is: recordings from Aria research glasses worn by people doing household activities in two real,
  laser-scanned spaces (an apartment and an office), with ground truth measured by a motion-capture system.
  The project page says 200 sequences and about 400 minutes; the tools documentation says 236.
  (https://www.projectaria.com/datasets/adt/ ,
  https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset)
- Sensors recorded: one colour camera and two monochrome side cameras at 30 frames per second, and two
  IMUs. (https://www.projectaria.com/datasets/adt/ ,
  https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset/data_format)
- Ground truth, all in separate files that can be withheld from the learner: the device's six-degree-of-
  freedom trajectory, the pose of every object per timestamp, per-pixel depth in millimetres and per-pixel
  object identity for all three cameras, 2-D and 3-D boxes, body skeleton and eye gaze.
  (https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset/data_format)
- Dynamic content: this is the one dataset here where things really move on their own. 398 objects, of which
  74 are dynamic and are carried and moved by the wearer or a second person.
  (https://www.projectaria.com/datasets/adt/)
- It is a recording, not a simulator. The agent cannot act; self-motion is logged as the trajectory and IMU.
  Object models (5 mm accuracy) are downloadable; whether the room models are downloadable is not stated.
  (https://www.projectaria.com/datasets/adt/)
- Access: submit an email address and accept a dataset licence; other uses need Meta's written permission.
  (https://www.projectaria.com/datasets/adt/ , https://www.projectaria.com/datasets/adt/license/)
- Tools: projectaria_tools, Apache-2.0, release 2.4.1 on 2026-12-03, active.
  (https://github.com/facebookresearch/projectaria_tools)
- Caveat for a legged robot: head-height human motion with gaze shifts, very unlike a robot 15 cm off the
  floor.
- Confidence: high on content; the sequence count is inconsistent between Meta's own pages.

### C6. InteriorGS (listed only to be excluded)

- 1,000 indoor scenes distributed as Gaussian splats with occupancy maps, but sampled from artist-created
  mesh scenes, so it is photoreal synthetic, not a model of real places. It is the majority of the scene set
  shipped with Habitat-GS. Access is gated on Hugging Face. (https://huggingface.co/datasets/spatialverse/interiorgs ,
  https://arxiv.org/html/2510.21307v1)
- Confidence: medium (from search summaries of the dataset pages).

---

## Comparison of the routes on the questions asked

| Route | Equipment | Colour | Depth | 2-D lidar | Collision included | Things can move | Reproducible | Video memory | Maturity |
|---|---|---|---|---|---|---|---|---|---|
| Published mesh in Habitat-Sim (Replica, HM3D) | none | yes, scan quality | exact | derive from depth | yes, navmesh | add rigid and URDF objects | not documented | small | mature, archived 2026-10 |
| Phone mesh in Habitat-Sim | lidar iPhone or iPad | yes | exact | derive from depth | yes, navmesh | add objects | not documented | small | as above |
| Phone mesh in MuJoCo (CPU) | lidar iPhone or iPad | yes | yes | yes, ray casts | only after convex split | yes, native physics | CPU engine reported reproducible | none needed | maintained, 4.1.0 |
| Splat in MuJoCo Warp | any phone, splat app | yes, no view-dependent colour | available, splat contribution unverified | via solid geometry | no, separate model | yes, native physics | new deterministic mode | not stated | maintained, feature new |
| Splat in Habitat-GS | any phone, splat app | yes, photographic | approximate | no | no, hand-drawn navmesh | scripted human avatars | not documented | 3 to 8 GB | active research code |
| Splat in Isaac Sim (NuRec) | stereo or phone photos | yes | yes | not documented | no, separate mesh | yes, native physics | not checked | 16 GB minimum | maintained, does not fit |
| GaussGym | lidar iPhone and Polycam | yes | yes | no | yes, automatic | no | not documented | not stated | stalled since 2025-10 |
| Mesh ray caster (Open3D), optional gsplat | lidar iPhone or published mesh | mesh or splat | exact from mesh | yes | distance check only | scripted meshes only | most likely, unverified | none to small | maintained libraries |
| Aria Digital Twin | none | recorded | ground truth | none | not applicable | yes, really moving | a file replay | none | maintained tools |

Sources for each cell are in the candidate sections above.

---

## Not checked

- Whether any renderer here produces byte-identical images across runs. No project documents it for
  rasterised or splat output. This must be measured on this workstation before any route is adopted.
- Whether Habitat-Sim's Conda package or Habitat-GS actually installs and runs on Ubuntu 24.04 with driver
  580 from a user-space micromamba. Nothing was installed.
- Whether MuJoCo ray casts (mj_multiRay) hit the true triangles of a scanned mesh or its convex hull. If the
  hull, lidar from a raw room scan would be wrong without convex splitting.
- Whether depth returned by MuJoCo Warp, Genesis Nyx or Isaac Sim's lidar includes the splat or only solid
  geometry.
- MuJoCo's own documentation statement on determinism (only downstream descriptions were found), and the new
  MuJoCo Warp determinism documentation referred to when the issue was closed.
- Video memory needed by MuJoCo Warp splat rendering and by Genesis Nyx; Nyx's licence, GPU and headless
  requirements.
- Whether Isaac Sim 6.2 starts at all on 12 GB with driver 580; only the published minimums were read.
- Whether Isaac Gym Preview 4 runs on Ubuntu 24.04 with glibc 2.39 (needed by GaussGym).
- Polycam's help-centre page on export formats (HTTP 403) and which Polycam modes process on the device
  versus in the cloud; current Matterport first-party prices.
- Whether the iPhone 17 Pro has lidar; whether the author owns any lidar-equipped Apple device.
- What RTAB-Map's database file and Polycam's raw-data export contain in detail (they are expected to hold
  the raw colour, depth and pose stream of the scan, which would itself be a recorded egocentric dataset of
  the author's home, but this was not confirmed today).
- Whether the Hiwonder ROSpider's shipped software can run RTAB-Map with its lidar and depth camera.
- Whether room and furniture models of the two Aria Digital Twin spaces are downloadable, and whether IMU
  data is inside the recording files (the project page lists two IMUs; the format page does not mention them).
- Open3D's supported Python versions and whether its ray caster is bit-reproducible across runs.
- The GitHub release numbering of 3DGRUT (its README mentions version 2.0.0 in June 2026 while the GitHub
  release list shows v1.1.0 dated 2026-06-10) and of gsplat (README mentions 1.6.0; latest GitHub release is
  v1.5.3 from 2025-07-04).
- Gibson and Matterport3D (older real-building scan sets that Habitat-Sim also supports) were not examined.
- Mesh quality from each phone app in a real home (holes behind furniture, mirrors, windows, thin chair
  legs). All estimates of manual work in this file are the writer's judgement, not measurements.
