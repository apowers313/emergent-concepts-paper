# SPEAR simulator check (web research, 2026-12-19)

Scope: SPEAR only, for comparison against MuJoCo 4.2 and NVIDIA Isaac. Use case: one small
legged robot (Mini Pupper or hexapod) with an egocentric depth camera, one environment, stepped
tick by tick from Python, on Ubuntu 24.04 with one RTX 4070 SUPER (12 GB), no root, no Docker,
no Conda, often no display.

Every claim is followed by the page it was read from today. "Unverified" means no page read
today states it. Nothing was installed or run.

Note on sources: Epic's own legal pages (unrealengine.com/eula/..., the Linux download page, the
EULA change log) returned HTTP 403 to direct fetches. Claims about them below come from search
engine excerpts of those pages or from Epic forum threads, and are labeled as such.

## Bottom line

SPEAR is the right project, is alive, and is under daily development, but it is a Python remote
control and camera layer for Unreal Engine, not a robot simulator. It ships no robots, no URDF or
MJCF importer, and one indoor apartment. Its best fit for this use is as a photorealistic
renderer driven by MuJoCo (MuJoCo does the physics, SPEAR draws the frame), and even that path
exists only for its one apartment scene. It needs Unreal Engine 5.5 (roughly 25 GB download, 40+
GB installed, behind an Epic account login) and a multi-step source build; there are no current
prebuilt binaries. The 12 GB card meets Epic's stated minimum for its sample worlds but is at the
low end.

## Identity, home, and activity

- The project is "SPEAR: A Simulator for Photorealistic Embodied AI Research", at GitHub
  spear-sim/spear: 630 stars, 52 forks, 2,317 commits on main.
  https://github.com/spear-sim/spear
- Origin at Intel is confirmed by the source headers: "Copyright (c) 2022 Intel" alongside
  "Copyright (c) 2025 The SPEAR Development Team".
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py
- The paper is arXiv 2607.06701, submitted 7 July 2026, accepted at ECCV 2026. Authors: Mike
  Roberts, Renhan Wang, Rushikesh Zawar, Rachith Dey-Prakash, Quentin Leboutet, Stephan R.
  Richter, Matthias Mueller, German Ros, Rui Tang, Stefan Leutenegger, Yannick Hold-Geoffroy,
  Kalyan Sunkavalli, Vladlen Koltun. https://arxiv.org/abs/2607.06701
- Affiliations listed in the paper: Adobe Research, Intel Labs, Manycore Tech Inc, Adobe, NVIDIA,
  ETH Zurich, Imperial College London. https://arxiv.org/html/2607.06701
- Latest commit: 18 Dec 2026 ("bump version and fix windows build"). The 15 most recent commits
  span 30 Nov to 18 Dec 2026 and are all by one person, mikeroberts3000.
  https://github.com/spear-sim/spear/commits/main
- Latest release: v1.1.0, dated 2026-09-05, with a sibling v1.1.0-ue58 for Unreal Engine 5.8.
  https://github.com/spear-sim/spear/releases/expanded_assets/v1.1.0
  https://github.com/spear-sim/spear/releases
- Earlier releases: v1.0.0 (1 Feb), v0.5.0 (16 Jun), v0.4.0 (31 Dec), v0.3.0 (21 Jul), v0.2.0
  (31 Mar), v0.1.0 (10 Dec). The releases page does not show years for these.
  https://github.com/spear-sim/spear/releases

## 1. Does it run on this machine?

- Unreal Engine version: 5.5 on the main branch; a ue-58 branch targets 5.8.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
- It must be built from source. The steps are: clone with submodules, pip install -e python,
  install the package into the editor's Python, build third-party libraries, build a Python
  extension (spear_ext), copy engine content, then build the Unreal project with Epic's build
  tool (optionally cook and package a standalone executable).
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
- Unreal Engine itself does NOT need to be built from source: on Linux the guide says to download
  the prebuilt engine from Epic's Linux page.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
- That download requires logging in to an Epic Games account (per the Arch Wiki, read through a
  search excerpt). The archive is about 25 GB, about 43 GB uncompressed.
  https://wiki.archlinux.org/title/Unreal_Engine_5
  A forum user says a 5.5.1 install should be under 40 GB depending on options; another reports
  5.5.0 on Linux growing past 150 GB.
  https://forums.unrealengine.com/t/how-much-space-does-unreal-5-5-need/2225232
  https://forums.unrealengine.com/t/engine-5-5-0-taking-up-more-than-150gb-linux/2148381
- Root: the Linux build uses the engine's bundled clang and libc++, but needs gcc, g++ and make
  already installed on the system. No step in the guide is stated to need root. Whether the whole
  chain works without root is unverified.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
- Prebuilt SPEAR binaries: none for current versions. The v1.1.0 release has only source
  archives. https://github.com/spear-sim/spear/releases/expanded_assets/v1.1.0
  Old prebuilt Linux binaries exist for v0.1.0 through v0.5.0, for example
  https://d3q9jkhps5jb4b.cloudfront.net/v0.5.0/SpearSim-v0.5.0-Linux-Shipping.zip
  (listed at https://github.com/spear-sim/spear/releases/tag/v0.5.0). Whether these links still
  serve files, and whether that old binary works with the current Python package, is unverified.
- Python: the guide uses Anaconda with Python 3.11 and creates a conda environment. The package
  itself is installed with pip (pip install -e python).
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
  The v1.0.0 release says SPEAR is usable from any Python environment.
  https://github.com/spear-sim/spear/releases
  Whether a uv-managed environment works in place of conda is unverified (plausible, since the
  install is pip-based, but the docs only show conda).
- Operating system: the guide says "Linux compatible with Unreal Engine 5.5" and names no
  distribution. https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
  Epic's current Linux requirements page (for UE 5.9) recommends Ubuntu 22.04, a GeForce 2080,
  8 GB or more graphics memory, 32 GB RAM, and NVIDIA driver 570 or later.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/linux-development-requirements-for-unreal-engine
  Ubuntu 24.04 with UE 5.5 specifically is unverified.
- Graphics memory: SPEAR states no number. Epic's Electric Dreams sample (one of the worlds SPEAR
  demonstrates) lists minimum RTX 2080 with 8 GB and recommended RTX 3080 with 10 GB or more, 32
  GB RAM minimum and 64 GB recommended.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/electric-dreams-environment-in-unreal-engine
- Display-less rendering: SPEAR's default configuration contains a commented-out launch argument
  "# renderoffscreen: null     # run in headless mode" and "# graphicsadapter: 0        # GPU
  ID", so the option is anticipated but off by default. The active defaults are a 512x512
  windowed game.
  https://raw.githubusercontent.com/spear-sim/spear/main/python/spear/config/default_config.spear.yaml
  The asset-pipeline tool run_editor_script.py also takes a --render-offscreen flag.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/designing_flexible_asset_pipelines.md
  On Linux with NVIDIA the docs suggest setting VK_ICD_FILENAMES to
  /usr/share/vulkan/icd.d/nvidia_icd.json.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/running_our_example_applications.md
  No SPEAR page read today reports a tested display-less Linux run. Unreal's own -RenderOffscreen
  on Linux Vulkan has mixed forum reports: it works for some, crashes for others, including a
  report on UE 5.8.4.
  https://forums.unrealengine.com/t/ue4-on-linux-from-ssh-with-no-display-but-with-gpu-and-rendering/156716
  https://forums.unrealengine.com/t/ue-5-8-4-linux-vulkan-gpu-hang-crash-with-renderoffscreen-during-pixel-streaming/2851098
- All published SPEAR benchmarks were run on Windows 11 with an RTX 4090.
  https://arxiv.org/html/2607.06701

## 2. Sensors

- Color: yes. The camera renders photorealistic images straight into a NumPy array.
  https://github.com/spear-sim/spear
- Depth: yes, in meters. The Hypersim example reads a buffer named SpDepthMeters and normalizes
  it "to max depth of 7.5 meters" for display. Whether it is planar depth or distance from the
  camera center is unverified.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
- Surface normals: yes (WorldNormal buffer). World position per pixel is also available
  (SpWorldPosition, in centimeters).
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
- Segmentation: yes. Object id images, semantic ids, semantic instance ids, and material ids; the
  v1.0.0 release cites 24-bit entity ids.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
  https://github.com/spear-sim/spear/releases
- Other buffers: metallic, roughness, ambient occlusion, diffuse color, diffuse-only and
  lighting-only passes (an intrinsic decomposition), and path-traced output.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
  https://github.com/spear-sim/spear/releases/tag/v1.1.0
- Several modalities can be produced in one rendering pass.
  https://github.com/spear-sim/spear/releases/tag/v1.1.0
- Depth and normal buffers are deliberately not anti-aliased; a user saw single-pixel depth
  speckles that the maintainer traced to real hairline gaps in scene meshes.
  https://github.com/spear-sim/spear/issues/317
- Resolution: set per camera component (the example sets 1920x1080, or follows the viewport, with
  per-component supersampling of 1 or 2).
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
- Field of view: the example aligns the camera to the viewport, field of view included, and does
  not set it directly. A direct field-of-view setter is unverified, though any Blueprint-exposed
  Unreal property can be set from Python.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
  https://github.com/spear-sim/spear/releases
- Lidar, ray casts, IMU: not mentioned in the paper, README, or examples list. Unverified. SPEAR
  exposes over 14K Unreal functions to Python, so Unreal's own line traces are presumably
  callable, but no example shows it. https://arxiv.org/html/2607.06701
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/running_our_example_applications.md

## 3. Stepping from Python

- Yes, synchronous. Work is written as a pair of blocks, "with instance.begin_frame():" and "with
  instance.end_frame():", which run at the start and end of one Unreal frame.
  https://raw.githubusercontent.com/spear-sim/spear/main/README.md
- The documented tick pattern: the world starts paused; each tick, unpause and apply actions in
  begin_frame, then read pixels and pause again in end_frame.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py
- The game starts paused by default (GAME_PAUSED: True).
  https://raw.githubusercontent.com/spear-sim/spear/main/python/spear/config/default_config.sp_services.yaml
- Time advance: a fixed step per frame, default "FIXED_DELTA_TIME: 0.033333 # 1.0/30.0", with
  Unreal's benchmarking mode on by default, so simulated time is decoupled from wall-clock time.
  https://raw.githubusercontent.com/spear-sim/spear/main/python/spear/config/default_config.sp_services.yaml
- Physics sub-stepping below 1/30 s is not documented; a physics settings override hook exists
  (OVERRIDE_PHYSICS_SETTINGS). Sub-step configuration is unverified.
  https://raw.githubusercontent.com/spear-sim/spear/main/python/spear/config/default_config.sp_services.yaml
- The paper notes each transaction runs within one frame but does not guarantee consecutive
  transactions land on consecutive frames; end_frame(single_step=True) exists to advance exactly
  one frame. https://arxiv.org/html/2607.06701
- Speed: 1920x1080 color into NumPy at 73.4 frames per second with 2 frames of latency, 64.8 with
  1 frame, 56.2 with zero latency; the bare Unreal application ran at 129.9. Hardware: Windows
  11, RTX 4090, 16-core Ryzen 9, 192 GB RAM. No figure for a 4070-class card or for Linux.
  https://arxiv.org/html/2607.06701
- After spawning a camera, the example waits for the engine to go idle, which advances at least 4
  frames. https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py

## 4. Repeatability

- The only determinism SPEAR claims is ordering: the work in a transaction runs in the written
  order within a single frame. The paper does not claim physics or image determinism across runs.
  https://arxiv.org/html/2607.06701
- Physics determinism across runs: unverified. A fixed time step is on by default, which is
  necessary but not sufficient.
  https://raw.githubusercontent.com/spear-sim/spear/main/python/spear/config/default_config.sp_services.yaml
- Image identity across runs: unverified, and there is evidence against it for color. The example
  code says "the rendered image will look better if we let temporal anti-aliasing etc accumulate
  additional information across frames", so the color image depends on preceding frames.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
  Lumen global illumination and Nanite have been in use since v0.3.0.
  https://github.com/spear-sim/spear/releases
- Depth and normals are not anti-aliased, and with a stationary camera a user saw depth speckles
  at the same pixels on repeated renders, which suggests the geometry buffers are stable.
  https://github.com/spear-sim/spear/issues/317
- Content streaming is a source of run-to-run variation: in a large city world a user got
  low-detail stand-in meshes in renders until a streaming check was added to the idle wait.
  https://github.com/spear-sim/spear/issues/314

## 5. Indoor worlds

- What ships today: one photorealistic apartment, apartment_0000, whose Unreal content is in the
  repository; it is the default scene. It was introduced in v0.3.0 under a Creative Commons
  license; the README says assets are CC0.
  https://github.com/spear-sim/spear/releases
  https://raw.githubusercontent.com/spear-sim/spear/main/README.md
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
- Also packaged: Unreal's own debug maps (Advanced_Lighting, MinimalDefault, StarterMap,
  ThirdPersonMap, VehicleExampleMap, VehicleOffroadExampleMap).
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/getting_started.md
- Older releases distributed more interiors as downloadable pak files: 10 Kujiale homes plus a
  warehouse for v0.4.0, and 23 more Kujiale homes announced in v0.5.0 (33 homes total). Linux
  pak URLs for v0.4.0 follow this pattern:
  https://d3q9jkhps5jb4b.cloudfront.net/v0.4.0/kujiale_0000-v0.4.0-Linux.pak (through
  kujiale_0009) and https://d3q9jkhps5jb4b.cloudfront.net/v0.4.0/warehouse_0000-v0.4.0-Linux.pak
  https://github.com/spear-sim/spear/releases/tag/v0.4.0
  The v0.5.0 release page gives no pak URLs for its 23 scenes.
  https://github.com/spear-sim/spear/releases/tag/v0.5.0
- These Kujiale scenes are not mentioned in the current README, the paper, or the v1.x release
  notes. Their file sizes, their license, whether the links still work, and whether paks cooked
  for an older engine load in a UE 5.5 build are all unverified. One user reported being unable
  to load an extracted pak scene in an Unreal project.
  https://github.com/spear-sim/spear/issues?q=is%3Aissue (issue 308)
- Interactivity: in the MuJoCo example for apartment_0000 a user pushes a chair, and the export
  pipeline generates a kinematic tree and collision geometry for the scene, so the apartment has
  movable and articulated parts. Which doors or drawers are articulated is unverified.
  https://arxiv.org/html/2607.06701
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/designing_flexible_asset_pipelines.md
- Any Unreal project can be used as a world: a tool installs the SPEAR plugins into an external
  project, which is then rebuilt.
  https://github.com/spear-sim/spear/tree/main/examples/control_game_animation_sample

## 6. Outdoor and nature worlds

- SPEAR ships no outdoor world of its own. It documents control of Epic's free sample projects:
  CitySample, StackOBot, CropoutSample, GameAnimationSample, ElectricDreams, HillsideSample,
  ContentSamples, MetaHumans.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/running_our_example_applications.md
- The nature candidate is Electric Dreams: a 4 km by 4 km level with a procedural forest, river
  bed, creek, and cliff, plus a smaller "resource friendly" close-range level. It is obtained
  through Fab and the Epic Games Launcher ("Add to My Library", then "Create Project"). Epic's
  page lists DirectX 12 and does not mention Linux or Vulkan.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/electric-dreams-environment-in-unreal-engine
  The Epic Games Launcher has no Linux version mentioned on any page read today; how to obtain
  Epic sample projects on a Linux-only machine is unverified.
- These worlds are heavy. The maintainer said CitySample took about 15 minutes to load on his
  laptop, and the paper notes HillsideSample renders noticeably slower than other simulators'
  default worlds. https://github.com/spear-sim/spear/issues/314 https://arxiv.org/html/2607.06701
- Fab license, general scope: "Use the assets commercially or privately", "usage is not limited
  to Unreal Engine", and you may not "Resell or redistribute the asset for free on a standalone
  basis or allow others to do the same". https://www.fab.com/eula
  That page is a summary; the full legal text was not readable today.
- Fab and learning systems: the restriction is per asset, through a "NoAI" tag. Epic's docs: "The
  NoAI meta tag indicates that an asset must not be used for generative AI data collection."
  https://dev.epicgames.com/documentation/en-us/fab/licenses-and-pricing-in-fab
  The Fab Terms of Service, as excerpted by search: "You may not use Content that is marked as
  "NoAI" (a) in datasets utilized by Generative AI Programs, (b) in the development of
  Generative AI Programs, or (c) as inputs to Generative AI Programs." (source page
  https://fab.com/terms-of-service ; a direct fetch returned only the page header)
  An Epic staff reply of 13 Oct 2026 says the Fab EULA governs and its wording is "as training
  inputs".
  https://forums.unrealengine.com/t/noai-content-inputs-or-training-inputs/2838630
  Reading: assets without the NoAI tag carry no such restriction; assets with it should not feed
  a learning system. Whether a non-generative cognitive-architecture experiment counts as a
  "Generative AI Program" depends on the EULA definition, which could not be read directly.
- Epic's own samples (Electric Dreams and the others) and Quixel Megascans: their specific
  license (the Epic Content License, sometimes labeled UE-only) could not be read today. A search
  excerpt of the Epic Content License change log says it added a prohibition on using NoAI
  content in generative AI datasets, development, or inputs.
  https://www.unrealengine.com/en-US/eula-change-log/content
  Whether Epic's samples or Megascans carry the NoAI tag is unverified.
- Research use is not addressed specifically by any Fab page read today.

## 7. Things that move and respond

- Rigid bodies: yes, Unreal physics. The simple agent example pushes a physics sphere with
  AddForce.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py
- Articulated objects: the apartment exports to a MuJoCo kinematic tree with collision geometry.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/designing_flexible_asset_pipelines.md
- Animated people: yes. Examples control Epic's humanoid character, MetaHumans, and a
  parkour-capable person in GameAnimationSample, and import motion-capture clips from Mixamo and
  the Humoto dataset.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/running_our_example_applications.md
  https://arxiv.org/html/2607.06701
- Animated animals: a zebra example (control_zebra_sample) exists on the ue-58 branch only.
  https://github.com/spear-sim/spear/releases/tag/v1.1.0
- A user asked whether SPEAR handles collisions for motion-capture character animation (issue
  340, closed Sep 2026); the answer was not read. https://github.com/spear-sim/spear/issues?q=is%3Aissue
- Navigation: points and shortest paths can be sampled from Unreal's navigation mesh.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/running_our_example_applications.md

## 8. Robots

- No robot ships in the current version. The plugin directory holds only SpContent, SpCore,
  SpModuleRules, SpServices, SpUnrealTypes. https://github.com/spear-sim/spear/tree/main/cpp/unreal_plugins
  The built-in agent is a sphere with a camera (BP_SphereAgent).
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py
- Earlier versions had an OpenBot wheeled robot and a Fetch mobile manipulator (v0.2.0 to
  v0.4.0). Neither appears in the current examples list.
  https://github.com/spear-sim/spear/releases
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/running_our_example_applications.md
- Legged robot: the only one is the quadruped robot character in Epic's GameAnimationSample for
  UE 5.8 (control_game_animation_sample_58, ue-58 branch). It is a game character driven by
  animation, not a physically simulated robot with joint torques (the 5.5 version of the example
  describes "a character that runs and jumps").
  https://github.com/spear-sim/spear/releases/tag/v1.1.0
  https://github.com/spear-sim/spear/tree/main/examples/control_game_animation_sample
- URDF or MJCF import into Unreal: not mentioned anywhere read today. Unverified, most likely
  absent. https://arxiv.org/html/2607.06701
- Physics engine: SPEAR never names one; it uses whatever the Unreal project uses. Unreal Engine
  5's built-in physics being Chaos, and its quality for legged contact, are unverified from
  today's reading.
- MuJoCo co-simulation: exists in one direction. An export pipeline turns the Unreal scene into a
  standalone MJCF file; MuJoCo then runs the physics and SPEAR reads MuJoCo's state and updates
  the Unreal scene to match, in real time, with "user-defined sub-stepping".
  https://arxiv.org/html/2607.06701
  https://github.com/spear-sim/spear/tree/main/examples/mujoco_interop
  The documented pipeline and example cover only apartment_0000.
  https://raw.githubusercontent.com/spear-sim/spear/main/docs/designing_flexible_asset_pipelines.md
  The exported MJCF can be used in MuJoCo with no Unreal at all; the maintainer said in 2024 that
  publishing exported MJCF for all scenes was planned but not done.
  https://github.com/spear-sim/spear/issues/295
- Consequence for a legged robot: the realistic route is to simulate the robot in MuJoCo (where
  Mini Pupper style MJCF models work natively), add the robot to the exported apartment MJCF,
  and mirror poses into Unreal for rendering. Putting a robot's visual meshes into the Unreal
  scene and syncing its links is not shown in any example. Unverified.

## 9. Ground truth access

- Object id images map to actors by "stable name": the example builds a list of actor names from
  ActorStableName for every id in the image, and derives semantic ids from the mesh folder name.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/render_image_hypersim/run.py
- Poses: any actor or component transform is readable through exposed Unreal functions (the
  example calls K2_GetComponentRotation). SPEAR exposes 14,485 Unreal functions and 53,537
  variables. https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py
  https://arxiv.org/html/2607.06701
- Actors can be found by name or path, spawned, and destroyed from Python.
  https://raw.githubusercontent.com/spear-sim/spear/main/examples/control_simple_agent/run.py
- In the MuJoCo route, MuJoCo's own state is the ground truth for everything it simulates.
  https://github.com/spear-sim/spear/issues/295

## 10. Licenses and fees

- SPEAR code: MIT. SPEAR assets: CC0. https://github.com/spear-sim/spear
- Kujiale and warehouse scene license: unverified.
- Unreal Engine: the EULA says "You may use the Licensed Technology free of charge for
  non-commercial purposes." (search excerpt of https://www.unrealengine.com/eula/unrealengine ;
  direct fetch returned 403)
- Epic's 2024 pricing post says the engine stays free for students, educators, hobbyists, and
  companies under $1 million annual gross revenue; non-game companies above that pay $1,850 per
  seat. (search excerpt of
  https://www.unrealengine.com/en-US/blog/we-are-updating-unreal-engine-twinmotion-and-realitycapture-pricing-in-late-april )
- A 10 Dec 2026 EULA update raised the seat revenue threshold from $1 million to $10 million.
  (search excerpt of https://www.unrealengine.com/en-US/eula-change-log/unreal)
- An earlier EULA clause barred using the engine "as a training input or prompt-based input into
  any Generative AI Program".
  https://forums.unrealengine.com/t/new-eula-ai-restriction/2068913
  A 30 Oct 2026 EULA update removed that restriction. (search excerpt of
  https://www.unrealengine.com/ue-devs-can-now-choose-to-train-ai-models-on-their-projects)
- Net: no fee for non-commercial research. The exact current EULA text is unverified firsthand.

## 11. Maintenance and community

- Very active but effectively one maintainer: all 15 latest commits are by mikeroberts3000.
  https://github.com/spear-sim/spear/commits/main
- Cadence: two releases in 2026 (v1.0.0 on 1 Feb, v1.1.0 on 5 Sep), 99 commits to main since
  v1.1.0. https://github.com/spear-sim/spear/releases/tag/v1.1.0
- Issues: 0 open, 89 total. https://github.com/spear-sim/spear/issues
  https://github.com/spear-sim/spear/issues?q=is%3Aissue
- Pain points seen in the issue list: build failures (pip install of the Python package, a UE 5.8
  third-party library build failing on a binary engine install, Windows and Xcode toolchain
  problems), loading old pak scenes, content streaming in big worlds, depth speckles, and a very
  slow git status on the repository. https://github.com/spear-sim/spear/issues?q=is%3Aissue
- The API has been reworked repeatedly: the robots and scene downloads of v0.2.0 to v0.5.0 are
  gone from current docs, and a config section name changed under a user's feet.
  https://github.com/spear-sim/spear/releases https://github.com/spear-sim/spear/issues/314
- No Linux-specific or display-less issue appears in the 25 most recent issues.
  https://github.com/spear-sim/spear/issues?q=is%3Aissue

## 12. Make or break for this use

- It is not a robot simulator. No robot, no robot importer, no joint-level control example. All
  legged-robot physics would have to come from MuJoCo, with SPEAR as the renderer.
- One ready indoor world. More worlds mean either old pak files of unknown status or Epic sample
  projects that need the Epic launcher and large disk and graphics memory.
- The MuJoCo bridge needs an Unreal-to-MJCF export per scene, documented only for the apartment.
  Collision geometry for a 4 km forest is not something the docs show.
- Setup cost is high on this machine: Epic account, tens of GB, a long source build, conda in
  every documented command, and display-less Linux rendering that is present as a commented-out
  option but not shown working.
- Color images depend on frame history (temporal anti-aliasing, Lumen), which conflicts with
  bit-identical replays; depth and normals look stable.
- What it does best: image quality and the range of ground-truth buffers (metric depth, normals,
  ids, materials) at 50 to 70 frames per second at 1080p on a 4090.
- A built-in MCP server lets an AI coding assistant drive a running Unreal world.
  https://github.com/spear-sim/spear/releases/tag/v1.1.0

## Could not verify

- Years of the v0.1.0 through v1.0.0 releases (the page shows day and month only).
- Whether the build works with no root, with uv in place of conda, and on Ubuntu 24.04.
- Disk needed for the SPEAR build itself, and graphics memory used by SPEAR scenes.
- A working display-less (offscreen Vulkan) run of SPEAR on Linux.
- Whether old Linux binaries and Kujiale pak links still download, their sizes and license, and
  whether they load in a current build.
- Depth convention (planar versus ray distance); a direct field-of-view setter; lidar, ray cast
  and IMU access.
- Physics and image determinism across runs; physics sub-step settings.
- Which apartment objects are articulated (doors, drawers).
- Any URDF or MJCF import into Unreal; rendering a MuJoCo-simulated robot's own body in Unreal.
- That Unreal's physics here is Chaos, and how good it is for legged contact.
- How to obtain Epic sample projects without the Epic Games Launcher on Linux.
- Full text of the Fab EULA (including its definition of "Generative AI Programs"), the Epic
  Content License, and the current Unreal Engine EULA; whether Epic samples or Megascans carry
  the NoAI tag.
- Performance on an RTX 4070 SUPER.
