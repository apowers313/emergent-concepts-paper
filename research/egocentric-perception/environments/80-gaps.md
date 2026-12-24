# Options the five environment surveys did not cover (completeness check, state on 2026-12-15)

Scope. Five surveys in this directory cover indoor simulators built on scans of real buildings, general robot
physics simulators, pipelines that turn a real place into a simulator, recorded real-world egocentric datasets,
and physical robots. This file lists what none of them considered: whole kinds of option, and individual
candidates inside a covered kind. Nothing was installed or downloaded.

How the facts were gathered. Web pages were read on 2026-12-15 through an automated tool that fetches a page
and summarizes it; figures and quoted phrases are as that tool reported them. "(read directly: URL)" means the
page itself was fetched. "(search summary: URL)" means only a search engine's summary of the page was seen,
which is weaker. "(from memory)" and "(reasoning)" mark statements that were not checked today. Re-read any
figure at its source before citing it in the paper.

## What the author should know from this angle

1. Nothing found here displaces the surveys' main routes for "a real place, the learner acts, runs on this
   workstation". The gaps add options at the edges: outdoors, cheaper first steps, and recordings with
   properties the surveys said did not exist.
2. The two cheapest egocentric steps are already inside the experiment platform and no survey listed them.
   The MiniGrid adapter has a switch (`--partial-obs`) that replaces the whole-map picture with MiniGrid's
   own agent-centred 7x7 view, and the platform ships a small home-made 3-D room with a depth camera and a
   moving sphere. Neither models the real world, but the first isolates the one new problem (the view moves
   when the agent moves) with no new software.
3. Survey 40 (recorded datasets) concluded that no public recording comes from a robot in ordinary homes
   with both a depth camera and a 2-D lidar. One exists and was missed: Robot@Home2 (five real apartments, 36
   rooms, four depth cameras plus a 2-D laser scanner, every pixel labelled with its object and room).
4. Street-scale recordings from cars are the only real-world recordings found, in any survey, where the
   things that move on their own (cars, pedestrians, cyclists) each carry an identity and a 3-D position in
   every frame, together with the logged motion of the recording vehicle. They are open-loop and a car is not
   a small legged robot, but they answer "real world, moving things, scoring-side ground truth" better than
   any indoor recording.
5. Closed-loop simulators rebuilt from real street recordings now exist (CARLA 1.0 with NVIDIA's neural
   reconstruction, AlpaSim, HUGSIM). The first two need more than this workstation offers (16 GB of video
   memory, Docker). HUGSIM installs in user space but its memory need is not published.
6. "Real photographs joined into a graph the agent hops along" (the idea behind the Matterport3D Simulator in
   survey 10) has two more published instances, one indoors and one outdoors. Both are no longer obtainable:
   the indoor one's website returns "not found" and Google has stopped distributing the outdoor one. The idea
   survives only as something to build from the author's own photographs.
7. Learned "world models" (neural networks that generate the next video frame from the last frames and an
   action) are a kind nobody considered. They should stay unconsidered for this project: the world they show
   is a network's guess, with no stable objects and no ground truth, so a learner would be discovering the
   habits of another model. Reasons are in section 6.
8. Remote real robots: one live service was found (FrodoBots Earth Rovers, small sidewalk robots driven over
   the mobile network). Its robots are sold out at the vendor today, it is camera-only and outdoors.
9. Cheap real-world closed loop without a walking robot: a camera that only turns (a pan-tilt camera, or the
   USD 399 to 499 Reachy Mini desktop robot). The view moves with the agent's action, the room is real,
   people and pets move on their own. Nobody listed it.
10. A machine fact that affects every "plug a sensor into the workstation" idea: the login account on this
    workstation is not a member of the `dialout` or `video` groups (checked with the `id` command), so a USB
    lidar or USB camera attached directly would not be readable without an administrator adding the account
    to those groups. Sensors should be read on the robot's or a Raspberry Pi's own computer and the files
    copied over.

## Summary table

"Real world" says how the candidate relates to real places. "Acts" says whether the learner's actions change
what it sees (closed loop) or a recording is replayed (open loop).

| Candidate | Kind | Real world | Acts | Runs here without root | State |
|---|---|---|---|---|---|
| MiniGrid agent-centred view (already in platform) | simulator | not at all | closed, discrete | yes, already installed | in use |
| Platform's own 3-D room ("sim3d") | simulator | not at all | closed, discrete | yes, already present | record-only today |
| ViZDoom | simulator | not at all (1993 game engine) | closed, discrete | yes, pip wheel, no GPU | active, 1.3.3 (2026-11-22) |
| MiniWorld | simulator | not at all | closed, discrete | pip; needs OpenGL context | deprecated 2025-08-11 |
| Animal-AI | simulator | not at all (animal-cognition test arenas) | closed | Unity build; headless not confirmed | active, v4.4.0 |
| Craftium / MineStudio (block worlds) | simulator | not at all | closed | Craftium wheel yes; MineStudio needs Java 8 and a virtual display | Craftium active; MineRL frozen since 2021 |
| CARLA 1.0 | simulator | hand-built towns; can replay real drives through neural reconstruction | closed, synchronous | package extracts in user space; asks for 16 GB video memory | active, 1.0 (2026-11-17) |
| UnrealZoo | simulator | artist-built scenes, 100+ | closed | 70 GB binary; memory need not stated | active, v3.1 (2026) |
| MetaUrban, UrbanVerse | simulator | procedural sidewalks; UrbanVerse lays out scenes from real city videos | closed | MetaUrban conda-style; UrbanVerse needs Isaac Sim | MetaUrban v0.1.0; UrbanVerse 2026 |
| MetaDrive | simulator | real traffic logs replayed in synthetic graphics | closed | pip (not confirmed today) | no release shown |
| Argoverse 2 | recorded | real streets, 6 US cities (cities from memory) | open | files only | open download |
| nuScenes | recorded | real streets | open | files only | account needed |
| KITTI-360 | recorded | real suburban streets | open | files only | registration |
| comma2k19 | recorded | one real highway | open | files only | open, MIT |
| HUGSIM | simulator from recordings | reconstructions of real drives | closed | pixi (user space); memory not stated | 23 commits, no release |
| AlpaSim | simulator from recordings | reconstructions of real drives | closed | Docker expected: BLOCKED | active |
| Wanderland | reconstruction | captured real urban spaces | data only so far | gated dataset | simulator code not confirmed released |
| Active Vision Dataset | recorded, graph of real photos | real homes and offices | closed, discrete hops | n/a | website returns 404 |
| StreetLearn, Google map tiles | recorded, graph of real photos | real streets | closed, discrete hops | n/a | distribution discontinued; terms forbid offline use |
| Photo lattice of the author's home | build-it-yourself | the author's home | closed, discrete hops | pure Python | an idea, not a tool |
| Navigation World Models | learned model | trained on real robot video | closed, generated | weights open; cost not stated | 4 commits |
| Cosmos, Genie, open video world models | learned model | trained on real video | closed, generated | 12 GB almost certainly too small | fast-moving |
| FrodoBots Earth Rovers | remote or owned real robot | real sidewalks | closed over mobile network | Python plus headless browser | robots sold out today |
| OffWorld Gym, Robotarium, RoboArena | remote real robots | real | varies | n/a | offline or not egocentric |
| Robot@Home2 | recorded | five real apartments | open | pip toolbox, 13 GB | v2.0.3 (2023) |
| Homes of New York | recorded | 22 real homes | open, hand tool actions logged | files only | 2023 |
| DROID | recorded | 564 real scenes | open, arm actions logged | files only | updates to 2025-04 |
| 3RScan, MultiScan | scene sets | real rooms scanned more than once | none (static scans) | files only | not checked in depth |
| TartanGround | recorded | synthetic photoreal | open | files only | 2025 |
| Camera that only turns (Reachy Mini, pan-tilt) | physical | the author's room | closed, rotation only | Wireless model yes; USB model needs device groups | on sale, about 90 days |
| Handheld recording at robot height | recorded by author | the author's home | open | files only | apps available |
| Cheap wheeled carriers (LeKiwi, OpenBot, DonkeyCar) | physical | the author's home | closed | robot-side | available |
| Yahboom Muto RS (hexapod) | physical | real | closed | robot-side | all variants sold out |
| Yahboom DOGZILLA S2, XGO Lite3, Pupper v3, Open Duck Mini | physical | real | closed | robot-side | mixed |

## 1. Already in the platform: the cheapest egocentric steps

### 1a. MiniGrid's agent-centred view

- What it is: MiniGrid (the small grid-world package the platform already runs) can hand out, instead of a
  picture of the whole map, a picture of the 7x7 block of cells in front of the agent, drawn from the agent's
  point of view. The platform's adapter already supports it: file
  `/home/apowers/Projects/knitwork/src/harness/gym_minigrid.py` wraps the environment in
  `RGBImgPartialObsWrapper` ("56x56x3 egocentric") when the run option `partial_obs` is set, and
  `/home/apowers/Projects/knitwork/tools/run.py` exposes it as `--partial-obs`. (read locally today)
- Why it matters: in this view a wall that was at the top of the picture slides to the side when the agent
  turns, and every blob's Location changes on every move. That is the defining difficulty of egocentric
  perception, with nothing else changed: same pixels, same actions, same byte-identical replay, same scoring.
  (reasoning)
- Real world: not at all. Moving content: the default environment (Dynamic Obstacles) has balls that move on
  their own; doors and keys exist in other MiniGrid environments. (from memory)
- Limits: it is still a flat grid seen in 2-D; there is no depth, no perspective, no occlusion by distance.
- Confidence: high that the switch exists; not checked whether any past run used it or whether current
  default settings still run with it.

### 1b. The platform's own 3-D room ("sim3d")

- What it is: `/home/apowers/Projects/knitwork/src/harness/gym_sim3d.py` is a pure-NumPy 3-D scene: a box
  room, three static boxes, one sphere moving on a seeded path, seen by a camera with four discrete actions
  (turn left, turn right, forward, back). It produces a depth image, a point cloud, and ground-truth poses
  kept on the scoring side. (read locally today)
- State: it can be recorded but not learned from. Its own header says no learner input module consumes depth
  or point clouds, so the platform refuses to compose a learning run with it. It exists to prove the
  recording path for 3-D sensors.
- Why it matters: it is the template every external simulator adapter is meant to copy, and it is the place
  to build and test a depth-image feature extractor before any external simulator is installed. (reasoning)
- Real world: not at all.

## 2. Light first-person simulators that are not the real world

These run on the processor alone or with trivial graphics, step synchronously from Python, and are
deterministic in design. None models a real place, so all of them are against the author's stated preference.
They are listed because nobody considered them and one (ViZDoom) is the lowest-cost way to get perspective,
depth and occlusion with scoring-side ground truth, if a stepping stone between grids and scans is wanted.

### 2a. ViZDoom

- What it is: a research wrapper around the 1993 game Doom. The agent sees the game screen and presses
  buttons.
- Current state: version 1.3.3, released 2026-11-22, maintained by the Farama Foundation. Prebuilt Linux
  packages for Python 3.11 to 3.15; on Python 3.10 it would compile from source. Only the optional audio
  needs a system package. Licence MIT for the wrapper; the engine underneath has mixed licences.
  (read directly: https://pypi.org/project/vizdoom/) The same page showed a package-provenance notice for
  this release (Linux and Windows files built by different workflow files of the same repository); look at
  it before installing.
- Sensors: screen image, depth buffer ("Access to the depth buffer (3D vision)"), a labels buffer
  ("Automatic labeling and categorization of game objects visible in the frame"), lists of all objects and of
  the map's sectors. No lidar; a 2-D range scan could be taken from one row of the depth buffer (reasoning).
- Actions: a list of buttons chosen by the user, for example TURN_LEFT and MOVE_FORWARD.
  (read directly: https://vizdoom.farama.org/api/python/doom_game/)
- Stepping and headless: "ViZDoom with window disabled can be used on Linux systems without X Server."
  Speed: "up to 7000 frames/steps per second in sync mode, single-threaded on a modern CPU."
- Reproducibility: a seed setter exists and whole episodes can be recorded and replayed ("All rewards,
  variables, and states are available when replaying the episode"). The documentation page read does not use
  the word deterministic; byte-identical replay is not confirmed.
- Moving and responding content: monsters that move on their own, doors that open, items that are picked up.
  (from memory; the standard scenarios)
- Ground truth separation: the labels and object lists are separate buffers that are off by default, so they
  can go to the scoring side only.
- Path to the robot: none. No robot body, no URDF import, no lidar model.
- Confidence: high on version, install and buffers; medium on byte-identical replay.

### 2b. MiniWorld

- A minimal 3-D interior simulator (rooms, hallways, mazes) from the same family as MiniGrid, drawn with
  OpenGL through the Pyglet library. Colour, depth and a top-down view. Its own README says: "This project
  has been deprecated due to a lack of wide spread community use", notice dated 2025-08-11.
  (read directly: https://github.com/Farama-Foundation/Miniworld) Not recommended over ViZDoom.

### 2c. Animal-AI

- What it is: a Unity-built arena for running animal-cognition experiments (detours, object permanence,
  delayed gratification) on artificial agents, with a library of 900 tasks. By design it is a laboratory
  setup, which is the opposite of the author's preference, but its tasks are the published tests for exactly
  the abilities a developmental architecture claims.
- Current state: described by its maintainers as "an active, open-source software engineering and research
  project"; latest release v4.4.0 dated 9 October (year not shown on the page), which added multiple agents
  and widened the ray-cast sensor from 12 to 18 object types. Licence Apache-2.0. Linux is described as
  "working and stable". (read directly: https://github.com/Kinds-of-Intelligence-CFI/animal-ai and
  https://github.com/Kinds-of-Intelligence-CFI/animal-ai/releases)
- Not confirmed: headless running, the action alphabet, determinism, and whether the Linux build runs on the
  NVIDIA driver here.

### 2d. Block worlds: Craftium and MineStudio

- Craftium: a research framework on Luanti (the open-source Minecraft-like engine formerly called Minetest),
  with the Gymnasium interface, published at ICML 2025. A prebuilt Linux package for Python 3.12 is offered
  from its GitHub releases; building from source needs many system packages, which is blocked here. It
  claims to be thousands of steps per second faster than Minecraft-based tools. Observation format, action
  alphabet, headless running and determinism were not stated on the page read.
  (read directly: https://github.com/mikelma/craftium)
- MineStudio: a Minecraft agent toolkit, version 1.1.4 (2025-05-28), licence MIT, layered on MineRL. It needs
  Java 8 and a virtual display (Xvfb or VirtualGL). (read directly: https://github.com/CraftJarvis/MineStudio)
  MineRL itself last released 0.4.4 on 2021-12-17. (read directly: https://pypi.org/project/minerl/) This
  workstation has a `java` command and Xvfb; the Java version was not checked.
- Judgement: a world where things move on their own (animals) and respond to the agent (blocks break), with
  discrete-ish actions, but not real, heavy to run, and with no robot path. Not recommended.

### 2e. DeepMind Lab

- Still a public repository, built from source with the Bazel build tool and system libraries; no release
  or maintenance statement was visible. (read directly: https://github.com/google-deepmind/lab) The source
  build needs system packages, so it is blocked here. Not recommended.

## 3. Outdoor and game-engine simulators

### 3a. CARLA

- What it is: the standard open driving simulator, built on Unreal Engine. A client written in Python steps
  the world and reads sensors. Pedestrians ("walkers") are first-class actors as well as cars.
- Current state: CARLA 1.0, release dated 2026-11-17 by its blog link, on Unreal Engine 5.8, for Ubuntu 22.04
  and 24.04, Python 3.10 to 3.15, shipped as a .tar.gz package plus a Docker image. The older Unreal Engine 4
  line (0.9.16 and earlier) is called obsolete in the 1.0 notes.
  (read directly: https://newreleases.io/project/github/carla-simulator/carla/release/1.0 ;
  https://github.com/carla-simulator/carla/releases)
- Hardware: the README for the 1.0 branch recommends "16 GB or more" of video memory and 32 GB of memory.
  (read directly: https://raw.githubusercontent.com/carla-simulator/carla/HEAD/README.md) This workstation
  has 12 GB. The older 0.9.16 line recommends "at least 8Gb of VRAM", about 20 GB of disk, and lists Ubuntu
  20.04 and 22.04 (not 24.04); its Python client installs with pip.
  (read directly: https://carla.readthedocs.io/en/0.9.16/start_quickstart/)
- How it models the real world: by default it does not; its towns are hand-built. Two exceptions. A tool
  builds road layouts from OpenStreetMap data. And 1.0 adds replay of recorded real drives through NVIDIA's
  neural reconstruction ("NuRec 26.04 turns a recorded real-world drive into a simulatable scene. CARLA
  controls physics and timing, while NuRec renders camera frames and lidar sweeps"). A search summary says
  this feature needs Docker with the NVIDIA container toolkit, which is not installed here.
- Sensors: colour, depth, semantic and instance segmentation cameras, lidar, IMU, GNSS (from memory for the
  classic set); 1.0 adds fisheye and ray-traced lens cameras and a solid-state lidar.
- Stepping: synchronous mode with a fixed time step, driven by the client: "The server will not compute the
  following step until the client sends a tick." It is a separate server process, not a library.
  (read directly: https://carla.readthedocs.io/en/latest/adv_synchrony_timestep/)
- Reproducibility: documented conditions (synchronous mode, fixed step, reload the world for each
  repetition, seed the traffic manager); 1.0 adds a `deterministic_collisions` setting. Byte-identical camera
  images are not claimed anywhere read.
- Moving and responding content: scripted traffic and pedestrians move on their own; vehicles collide and
  doors of vehicles open. Rich compared with any scan.
- Path to the robot: none for legs. The agent could be a walker or a small vehicle carrying the robot's
  sensors (reasoning). No URDF import in the pages read.
- Licence: code MIT, CARLA assets CC-BY, Unreal Engine under Epic's terms.
- Verdict: the best-maintained outdoor simulator, but artificial towns, a street scale wrong for a 20 cm
  robot, and 1.0 exceeds this graphics card. Only relevant if the author wants outdoors.
- Confidence: high on versions and the 16 GB figure; medium on whether 0.9.16 runs on Ubuntu 24.04.

### 3b. UnrealZoo, SPEAR, Project AirSim

- UnrealZoo: a collection of more than 100 Unreal Engine scenes with a Gym-style Python interface, version
  v3.1 (2026). Playable bodies include people, robot dogs, drones, cars and animals; observations include
  colour, depth, object masks and lidar point clouds. The recommended package is about 70 GB. Code licence
  Apache-2.0; binaries are on Hugging Face and ModelScope; scene assets come from a commercial marketplace
  with unstated terms. The page does not say any scene is a copy of a real place, states no memory
  requirement, and says the newest features are "verified primarily on Windows".
  (read directly: https://github.com/UnrealZoo/unrealzoo-gym) It is the only game-engine collection found
  with a ready quadruped body, which is why it is listed.
- SPEAR: a Python library that controls any Unreal Engine application frame by frame (begin a frame, apply
  actions, read observations at the end of the same frame). Code MIT. Scenes are Epic's sample projects.
  (read directly: https://github.com/spear-sim/spear) A tool for building an environment, not an environment.
- Project AirSim: the successor of Microsoft's AirSim, now maintained by a company called IAMAI, licence MIT,
  for drones and ground vehicles on Unreal Engine 5; Ubuntu 22.04 is the tested system. The original AirSim
  is archived. (read directly: https://github.com/iamaisim/ProjectAirSim) Aimed at aircraft; not a fit.
- None of the three is checked for running without root on this machine.

### 3c. Sidewalk-scale simulators: MetaUrban and UrbanVerse

- MetaUrban: a simulator for small delivery robots and wheelchairs on procedurally generated city blocks,
  with pedestrians and vehicles that move. Version v0.1.0, licence Apache-2.0, sensors colour, depth,
  semantic and lidar, about 60 frames per second using about 2 GB of video memory by its own benchmark;
  recommends 3 GB of video memory. Install is a conda environment plus compiling a crowd-motion component;
  the full asset set is behind a registration form. Scenes are generated, not real.
  (read directly: https://github.com/metadriverse/metaurban)
- UrbanVerse (ICLR 2026): lays out simulated street scenes to match real city-tour videos, using a library
  of 100,000 modelled 3-D objects; 160 scenes from 24 countries, published as scene files for NVIDIA Isaac
  Sim under CC BY 4.0. The layout comes from real places; the objects and surfaces are models. It needs
  Isaac Sim, which survey 20 found to be below its documented 16 GB minimum on this machine.
  (search summary: https://arxiv.org/abs/2510.15018 ;
  https://huggingface.co/datasets/UCLA-VAIL/UrbanVerse-Training-Scenes)

### 3d. MetaDrive: real traffic motion in synthetic graphics

- A light driving simulator (licence Apache-2.0, "up to +1000 FPS on a standard PC") that can replay
  recorded real traffic scenes from the nuScenes and Waymo datasets, with the other vehicles either following
  their recorded paths or reacting to the agent. Observations include colour, depth, semantic images and
  point clouds. (read directly: https://github.com/metadriverse/metadrive)
- How it models the real world: the motion of the other road users is real; everything the camera sees is
  simple synthetic graphics. That is the reverse of a static scan (real appearance, no motion).
- Not confirmed today: the pip package name, headless running, the action alphabet, determinism.

## 4. Street-scale real recordings from cars

Why this family was missed and why it matters. Survey 40 covered cameras on heads and on robots. Car
recordings are the mature end of the same idea, and they have what almost no other recording has: every
moving thing in view is labelled with an identity and a 3-D box in every frame, and the recording vehicle's
own motion is logged. For a learner that predicts the next-tick change of every tracked blob, they are the
only real recordings where "did the blob move because I moved or because it moved" can be scored for many
independent movers. Limits: open loop, a car's point of view and speed, large 3-D lidars rather than a 2-D
one, no depth camera, and nothing responds to the recorder.

- Argoverse 2 Sensor Dataset: 1,000 scenes of 15 seconds, seven surround cameras and two forward stereo
  cameras, two lidars at 10 scans per second, six-axis vehicle pose at every timestamp, 3-D boxes for 30
  object classes described as tracking annotations. About 1 TB. Licence CC BY-NC-SA 4.0 (non-commercial).
  Direct download links with no account mentioned. A companion set has 20,000 unlabelled lidar scenes of 30
  seconds. (read directly: https://www.argoverse.org/av2.html)
- nuScenes: 1,000 scenes of 20 seconds, six cameras, five radars, one lidar, 3-D boxes for 23 classes with 8
  attributes. (read directly: https://arxiv.org/abs/1903.11027) A separate add-on carries the vehicle's own
  signals, and downloading needs an account and acceptance of terms; the licence is reported as CC BY-NC-SA
  4.0. (search summary: https://raw.githubusercontent.com/nutonomy/nuscenes-devkit/master/README.md)
- KITTI-360: 73.7 km of suburban driving, about 83,000 frames from each of four cameras, a 3-D lidar, a
  second laser scanner mounted to sweep the scene as the car moves, and an inertial and satellite positioning
  unit. Static and moving things are both labelled, and "each instance keeps a consistent ID across all
  frames". Licence CC BY-NC-SA 3.0; registration required.
  (read directly: https://www.cvlibs.net/datasets/kitti-360/)
- comma2k19: 33 hours on one California highway in 2,019 one-minute segments, with a road camera and the
  car's own signals (steering angle, speed, wheel speeds), inertial and satellite data, and fused poses.
  Licence MIT, about 100 GB by torrent. No object labels.
  (read directly: https://github.com/commaai/comma2k19) The one option in this family with the driver's
  steering logged under a fully permissive licence.
- Waymo Open Dataset: non-commercial licence dated March 2025, access by signing in with a Google account
  and accepting it, with conditions on publishing trained models.
  (read directly: https://waymo.com/open/terms/) Contents not re-checked today.
- Web walking video (CityWalker): a 2025 navigation project trained on more than 2,000 hours of city walking
  and driving videos from the internet, with self-motion estimated afterwards by visual odometry. The videos
  are internet videos, not a distributed dataset with a licence. (search summary:
  https://github.com/ai4ce/citywalker) Set aside: no logged actions, no labels, unclear rights.

## 5. Closed-loop simulators rebuilt from real street recordings

This is the hybrid the task asked about: recorded real sensor data supplies the appearance, a simulator
supplies the consequences of the agent's own actions. Survey 30 covers the indoor, build-it-yourself version
(scan a room, render it as a Gaussian splat). The street-scale version is further along as a product.

- CARLA 1.0 with NuRec: see 3a. Needs Docker and 16 GB of video memory. Blocked here.
- AlpaSim (NVIDIA): an open simulator (licence Apache-2.0) for testing driving software in closed loop inside
  neural reconstructions of real drives, using NVIDIA's published reconstruction scenes. It is built as
  separate services talking over a network protocol, and its local tutorial uses Docker Compose. Cameras
  only on the page read; memory need not stated. (read directly: https://github.com/NVlabs/alpasim) Docker
  is not installed here, and the service design is the opposite of a library stepped one tick at a time.
- HUGSIM: a research closed-loop driving simulator (licence MIT) whose scenes are Gaussian-splat
  reconstructions of real drives from KITTI-360, Waymo, nuScenes and PandaSet, with inserted 3-D cars. It
  creates a Gym-style environment and installs with pixi, a single-file package manager that needs no root.
  Scenes download from Hugging Face. Camera images are confirmed; depth, lidar, the action format, video
  memory need, and whether the inserted cars react are not stated on the page.
  (read directly: https://github.com/hyzhou404/HUGSIM) It is the one candidate in this family that might run
  on this machine. It has 23 commits and no releases, so treat it as research code.
- NAVSIM: a driving benchmark on real logs. Its second version adds synthetic views near the planned path,
  but describes itself as "neither sequential nor interactive". Not an environment. Latest numbered release
  v2.2, 2025-04-28. (read directly: https://github.com/autonomousvision/navsim)
- Wanderland (CVPR 2026): a capture-and-reconstruction method and dataset of real urban spaces (walkways,
  plazas, building surroundings) recorded with a multi-sensor handheld device, giving metric-scale geometry
  plus a splat for appearance. It was written because, in its authors' words as summarized, splats made from
  video alone are "unsuitable for benchmarking" navigation. The dataset is on Hugging Face under Apache-2.0
  behind a contact-information gate; data and a reconstruction benchmark were released 2026-01-17; whether
  the simulator code is out was not confirmed. (search summary: https://arxiv.org/abs/2511.20620 ;
  https://github.com/ai4ce/wanderland ; https://huggingface.co/datasets/ai4ce/wanderland) The closest thing
  found to "HM3D for outdoor pedestrian spaces". Static scenes: nothing in them moves.

## 6. Real photographs joined into a graph

The idea: photograph a place from many nearby positions and headings, record which photograph lies one step
forward, one step back, one turn left and so on, and let the agent hop between photographs with discrete
actions. Every observation is a real photograph, replay is byte-identical by construction, and the action
alphabet is exactly the platform's. The cost: the world is frozen at the moment of capture (nothing moves,
nothing responds), and positions are quantised. Survey 10 covers one instance (Matterport3D Simulator).

- Active Vision Dataset (2017): colour-and-depth photographs taken by a robot at a dense grid of positions
  in real homes and offices, with pointers between images for forward, backward, left, right and rotations,
  and boxes around object instances. The search index still describes "30,000+ RGBD images", "15 scenes",
  "70,000+ 2D bounding boxes" (search summary: https://www.cs.unc.edu/~ammirato/active_vision_dataset_website ;
  paper https://arxiv.org/abs/1702.08272). Today both the site's front page and its download page returned
  HTTP 404. The loading code is still at https://github.com/ammirato/active_vision_dataset_processing. No
  mirror was found. Status: probably unobtainable without writing to its authors. It had exactly the sensors
  wanted (a depth camera at robot height in real homes), so it is worth one email.
- StreetLearn (Google Street View panoramas of Manhattan and Pittsburgh, about 143,000 panoramas, with a
  Gym-style Python interface and five discrete actions): the code is public under Apache-2.0, but the data
  page says "we had to make the decision to discontinue distributing the StreetLearn dataset".
  (read directly: https://sites.google.com/view/streetlearn/dataset ;
  https://github.com/google-deepmind/streetlearn) Dead.
- Google's own map services as a live source: the policy for Street View and Photorealistic 3D Tiles forbids
  it. "you must not pre-fetch, index, store, or cache any Content", offline use is prohibited, and image
  analysis and "Object detection or identification" are named as prohibited uses.
  (read directly: https://developers.google.com/maps/documentation/tile/policies) A research platform called
  V-IRL (2024) is built on such services; its repository page states no licence.
  (read directly: https://github.com/VIRL-Platform/VIRL) Not usable for this project.
- Build it at home (an idea, not an existing tool; all reasoning): drive or carry the robot's own sensors to
  the nodes of a lattice in the author's home (for example every 25 cm, eight headings), store the colour
  image, depth image and lidar scan at each node, and serve them through a 50-line Python environment whose
  actions move between nodes. This gives real sensors, real noise, the real home, closed loop, discrete
  actions and byte-identical replay with no simulator and no graphics card. It gives a frozen world. A room
  of 4 m by 4 m at 25 cm and eight headings is about 2,000 captures. It needs the robot's position at each
  capture, which the lidar mapping software on either candidate robot can supply. Compared with the splat
  route in survey 30 it trades smooth motion for zero rendering error.

## 7. Learned world models (recommended against)

What they are: neural networks trained on video that generate the next frames given the previous frames and
an action, so that a program can "walk around" inside the generated video.

- Navigation World Models (Meta, CVPR 2025): a one-billion-parameter model that "predicts future visual
  observations" from "past observations and navigation actions", trained on robot navigation recordings
  (RECON, SCAND, HuRoN, TartanDrive, all covered in survey 40). Code and weights are public, licence CC
  BY-NC 4.0, weights on Hugging Face. The repository has 4 commits; the cost of generating one frame is not
  stated; its examples use 8 graphics cards for planning runs.
  (read directly: https://github.com/facebookresearch/nwm ; https://arxiv.org/abs/2412.03572)
- NVIDIA Cosmos: the Cosmos-Predict2.5 repository (code Apache-2.0, weights under NVIDIA's own open model
  licence) includes a robot "action-conditioned" 2-billion-parameter model, last release 2026-02-23, and now
  says it "is no longer under active development" and points to Cosmos 3. No memory figure for the
  action-conditioned model was found; the previous generation's smaller model is reported at roughly 26 to
  33 GB. (read directly: https://github.com/nvidia-cosmos/cosmos-predict2.5 ; search summary:
  https://docs.nvidia.com/cosmos/latest/predict2/model_matrix.html)
- Google Genie: offered through a consumer product ("Project Genie") to subscribers of Google's top AI plan
  in the United States since January 2026; a Google post titled "Genie 4 is now available" exists. No
  programming interface was found. (search summary:
  https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie/)
- Open-weight interactive video models seen in one search and not examined: Matrix-Game 2.0, LingBot-World,
  AlayaWorld, DreamForge-World.

Why this kind does not fit, judged against the harness's needs (reasoning):
- No ground truth. There are no objects behind the pixels, so nothing for the scoring side to hold.
- No persistence. Turn away and back and the scene may differ. A learner predicting next-tick change would
  be scored against another model's inconsistencies.
- The regularities to be discovered are the generator's, learned from its training videos. A result would
  say something about that network, not about the world. This cuts against "models the real world" more
  deeply than a toy room does, because a toy room is at least consistent.
- Cost and memory: billions of parameters per frame on a 12 GB card.
- Reproducible only to the extent the graphics card's arithmetic is.

## 8. Remote real robots

- FrodoBots Earth Rovers: small four-wheeled sidewalk robots connected over the 4G mobile network. An open
  kit (version v6.3) runs a local Python web service through which a program reads front and rear camera
  frames, satellite position, accelerometer, gyroscope, magnetometer, wheel speeds and battery, and sends
  drive commands as two numbers from -1 to 1 (forward and turn), typically 10 times a second. It works on a
  robot you own, or on the company's remote robots through "missions". The kit drives the vendor's web page
  with its own downloaded headless browser, which needs no root.
  (read directly: https://github.com/frodobots-org/earth-rovers-sdk)
  The vendor's shop lists the EarthRover Zero at USD 399 and the Mini+ at USD 349, both sold out today, and
  says a 4G SIM card with a data plan is needed. (read directly: https://shop.frodobots.com/)
  A yearly competition (third round at the IROS 2026 conference, 27 September to 1 October 2026) gave
  participating teams the kit and real-world evaluation for free, and names a larger recording than survey
  40 lists: Berkeley-FrodoBots-7K, about 7,000 hours, with re-estimated action labels.
  (search summary: https://earth-rover-challenge.github.io/)
  Fit: real world, real weather, real pedestrians; continuous drive commands that are easy to reduce to a
  discrete alphabet; colour cameras only, no depth and no lidar; outdoors only; network delay on every
  tick; no ground truth; not reproducible live (recordings are). Not a path to a legged robot's sensors.
- OffWorld Gym (a real wheeled robot in an enclosure, offered through the Gym interface with four discrete
  actions and a colour or depth camera): its repository says it "is undergoing maintenance and upgrades, and
  the real environment is inaccessible". (read directly: https://github.com/offworld-projects/offworld-gym)
- Robotarium (Georgia Tech's remote swarm laboratory): only 2016 to 2020 material was found; nothing on its
  state today. Its robots are small wheeled units observed by overhead cameras (from memory), so it is not
  an egocentric environment in any case. (search summary:
  https://www.news.gatech.edu/2017/08/23/georgia-tech-opens-robotics-lab-world)
- RoboArena (2025): a network of university robot arms that runs submitted control policies and compares
  them in pairs. It evaluates finished arm policies; it is not a place an online learner can live in.
  (search summary: https://arxiv.org/abs/2506.18123)
- Conclusion: no remote laboratory offers a small legged or indoor mobile robot with depth and lidar.

## 9. Real-home recordings the dataset survey missed

### 9a. Robot@Home2

- What it is: recordings from a wheeled robot driven through "five domestic settings", 36 rooms, more than
  87,000 timestamped observations, with "a rig of 4 RGB-D cameras" covering 180 degrees horizontally and 58
  degrees vertically "plus a 2D laser scanner". Ground truth: per-pixel object and room labels on every
  image, labelled 3-D reconstructions, 2-D maps and room-connectivity graphs.
  (read directly: https://zenodo.org/records/7811795)
- Format and access: one SQLite database plus PNG images; a Python package (`pip install robotathome`);
  version 2.0.3, published 2023-07-26; 13.0 GB on Zenodo (database 517 MB, files 12.5 GB). Licence CC BY 4.0
  on Zenodo, MIT on the code repository. Open download, no form.
  (read directly: https://github.com/goyoambrosio/RobotAtHome2 and the Zenodo page; the Zenodo page notes
  that a newer version exists, which was not opened)
- Against the harness needs: depth cameras and a 2-D lidar together, in real lived-in apartments, with
  scoring-side labels: the combination survey 40 reported as missing. Open loop. Nothing is said about
  logged velocity commands or odometry in the pages read; recorded total duration, frame rates and camera
  height are also not stated there. The homes are static during capture as far as the description goes, so
  the only change is self-motion.
- Confidence: high on existence, sensors and licence; unknown on commands, odometry, rates and duration.

### 9b. Recordings in which things respond to the recorder, with the action logged

Survey 40 listed as a gap "any recording in which objects respond to the recorder and the cause is logged".
Two families fill it, both about hands and arms rather than walking:

- Homes of New York (the dataset of the Dobb-E project): 22 real New York homes, 216 environments, 5,620
  short recordings, about 13 hours and 1.5 million frames, made with a grabber stick carrying an iPhone.
  Colour and depth at 30 frames per second, with the six-axis pose of the gripper and its opening logged as
  the action. Colour-only version 814 MB; colour-plus-depth 77 GB on Google Drive. No dataset licence is
  stated (the website is CC BY-NC-SA 4.0, the code MIT). The recorded activities are of the kind "open a
  cabinet door, pull a drawer, pick up a bottle". (read directly: https://dobb-e.com/)
- DROID: 76,000 recordings, about 350 hours, 564 scenes and 86 tasks, from a seven-joint robot arm with a
  wrist camera and two outside stereo cameras, actions logged, collected at 13 institutions. Licence not
  stated on the page read; latest update April 2025. (read directly: https://droid-dataset.github.io/)
- Fit: real places, objects that respond, cause logged; but short clips of manipulation with a fixed base,
  no locomotion, no lidar. Useful only if the author wants to test "my action changed that object" on real
  data before a simulator provides it.

### 9c. Real rooms scanned more than once

- 3RScan: "1482 RGB-D scans of 478 environments across multiple time steps", with the objects that moved or
  changed between scans matched to each other; licence reported as CC BY-NC-SA 4.0 by a third party.
  MultiScan: "273 scans of 117 indoor scenes containing 10957 objects and 5129 parts", scanned with doors
  and drawers in different positions. (search summary: https://github.com/WaldJohannaU/3RScan ;
  https://3dlg-hcvc.github.io/multiscan/)
- Why they are noted: every scene set in surveys 10 and 30 is one frozen moment. These are the real-scan
  sets where the same room exists in two or more states, which is the raw material for "a door that is open
  in one episode and closed in the next" inside a scan-based simulator (reasoning). Neither was checked for
  loading into any simulator.

### 9d. TartanGround (synthetic, listed for completeness)

- A 2025 recorded dataset from photoreal simulated environments: 63 environments, 878 trajectories, about
  1.44 million samples, with trajectories that "mimic wheeled and legged platforms", six stereo camera
  pairs, depth, semantic labels, simulated lidar and inertial data, and joint states for the quadruped
  trajectories. Licence CC BY 4.0. Ground-truth poses are logged; control actions are not mentioned.
  (read directly: https://tartanair.org/tartanground/) Not real, so below the real recordings.

## 10. Cheap real-world steps before a legged robot

### 10a. A camera that only turns

- The idea (reasoning): the smallest real egocentric agent is a camera on a motor. Its actions are turn
  left, turn right, tilt up, tilt down, stay. The view shifts when it acts, the room is real, people and
  pets move on their own, and nothing can be broken. It has no translation, so there is no change of
  distance and no parallax, and nothing responds to it. It tests exactly the separation of "the picture
  changed because I turned" from "the picture changed because something moved".
- Reachy Mini (Pollen Robotics and Hugging Face): a desktop robot with a head that moves in six axes, a body
  that rotates, and a wide-angle camera. The Lite model (USD 399) is driven from the user's own computer
  over USB; the Wireless model (USD 499) has its own Raspberry Pi computer, Wi-Fi, a battery and an inertial
  sensor. Delivery is quoted at about 90 days. (search summary: https://huggingface.co/blog/reachy-mini)
  The software is Apache-2.0 and includes a MuJoCo simulation of the robot, started with a `--sim` option,
  "No hardware required". (read directly: https://github.com/pollen-robotics/reachy_mini ; search summary:
  https://huggingface.co/docs/reachy_mini/platforms/simulation/get_started) A reseller lists the camera as
  120 degrees and 12 megapixels (search summary: https://wiki.seeedstudio.com/reachymini_getting_started/).
- This machine: the Lite model would appear as USB devices, which this account cannot open (see point 10 at
  the top). The Wireless model is reached over the network and avoids that. (reasoning)
- A generic pan-tilt bracket with a camera on a Raspberry Pi does the same for less; no product was checked.

### 10b. Handheld recording at robot height

- The idea (reasoning): before buying a robot, carry a sensor through the home at 15 to 25 cm above the
  floor and replay the recording open-loop, exactly as survey 50 describes for a robot's own recordings.
  It answers "what does a home look like from down there, and can the feature extractors cope" for almost
  nothing.
- With a phone: Stray Scanner records colour images, lidar depth frames with confidence maps, a camera
  position estimate for every frame, the camera calibration and inertial measurements, and exports them as
  files; it needs a lidar-equipped iPhone or iPad. Record3D exports colour-plus-depth video with poses in
  its metadata file. (search summary: https://apps.apple.com/app/id1557051662 ;
  https://github.com/marek-simonik/record3d/issues/27) The phone's pose estimate stands in for odometry,
  and its frame-to-frame difference can be reduced to the discrete alphabet (forward, turn left and so on).
- With the robot's own sensors: the 2-D lidar and depth camera used by the ROSpider are sold separately
  (survey 50 gives the models). Mounted on a stick with a Raspberry Pi they give the real sensor data
  without the legs. Not priced here.
- Limit: a hand is not a gait. The camera shake of a walking hexapod is absent.

### 10c. Cheap wheeled carriers not in survey 50

Survey 50 covers the TurtleBot family as the wheeled baseline. Cheaper carriers exist:

- LeKiwi: an open-source three-wheeled base that moves in any direction without turning (so "strafe" is a
  real action), from the LeRobot community. A commercial base kit is listed at USD 179 to 299; cameras are
  bought separately. XLeRobot is a taller open design on a similar base for about USD 660 in parts.
  (search summary: https://github.com/sigrobotics-uiuc/lekiwi ; https://xlerobot.readthedocs.io)
- OpenBot: a roughly USD 50 wheeled body driven by an Android phone, licence MIT.
  (read directly: https://github.com/ob-f/OpenBot)
- Donkey Car: an open remote-control-car platform, release 5.4.0, which records camera images with the
  steering and throttle commands. (read directly: https://github.com/autorope/donkeycar/releases)
- None of these has a lidar or a depth camera by default; they are sensor carriers.

### 10d. Small legged robots not in survey 50

- Yahboom Muto RS: an 18-servo hexapod on ROS 2 for the Raspberry Pi 5, sold with a choice of two 2-D lidar
  kits and a depth camera. It is the direct competitor of the Hiwonder ROSpider. The vendor's store lists
  USD 914 for one variant and marks every variant "Sold out" today. The vendor mentions RViz (a viewer) and
  no Gazebo model or robot description file. (read directly: https://www.yahboom.store/products/muto-rs ;
  https://github.com/YahboomTechnology/Muto-RS) Resellers list other prices and stock.
- Yahboom DOGZILLA S2: a 12-servo quadruped with a lidar and camera on ROS 2 Humble for the Raspberry Pi 5,
  about USD 717 to 971 without the Pi at resellers. A Gazebo simulation is mentioned for the smaller S1
  model only. (search summary: https://github.com/YahboomTechnology/DOGZILLA and reseller pages)
- Luwu XGO Lite3: a quadruped with a three-joint arm and a Raspberry Pi compute module; prices reported
  from USD 765 upward and inconsistent between sellers. (search summary:
  https://openelab.io/products/xgo-lite3-ai-quadruped-robot)
- Stanford Pupper v3 (USD 1,320 at one reseller, backordered), Open Duck Mini (a do-it-yourself two-legged
  robot with a parts target under USD 400) and Pollen Robotics' Microduck (an assembled two-legged robot at
  USD 399 with first deliveries "targeted before Christmas 2026"). (search summary:
  https://aifitlab.com/products/pupper-v3-stanford-open-source-robotics-dog ;
  https://openelab.io/blogs/learn/microduck-vs-open-duck-mini)
- None of these changes survey 50's picture: the ROSpider remains the only small legged kit found with
  lidar, depth camera and inertial sensor that is in stock, and none of these has a better simulator story
  than the Mini Pupper 4.

## Kinds where nothing important was found missing

- General robot physics simulators (survey 20). Two engines are not on its list and were not researched
  today: RaiSim (a closed-source legged-robot engine) and Project Chrono. Neither would change the
  conclusion that MuJoCo is the one that installs here with pip and steps as a library. (from memory)
- Cameras on adult heads and on infant heads (survey 40). No further corpus was looked for; none is known to
  me that changes its picture.
- Phone scanning apps and splat simulators (survey 30). Nothing missing for indoors; the outdoor
  counterpart is Wanderland (section 5).
- Indoor real-scan simulators (survey 10). Nothing missing as a simulator. The missing pieces are scene sets
  (section 9c) and the photograph-graph idea (section 6).

## A different way around this machine's limits (not researched)

Several strong candidates in the other surveys are blocked only by this workstation: no root, no Docker, 12
GB of video memory. Renting a machine with root, Docker and a 24 or 48 GB card by the hour removes all three
at once and makes Isaac Sim, CARLA 1.0, AlpaSim and ThreeDWorld installable. It also puts the experiment
platform, its archives and its viewer on a second machine. No prices or providers were checked. It is a
decision about money and workflow for the author, not an environment.

## Recommendation from this angle

1. Before any new software: run the existing learner with `--partial-obs` on MiniGrid. It costs one flag
   and shows what breaks when the view moves with the agent.
2. Add Robot@Home2 to the shortlist of open-loop recordings in survey 40. It is small, open, real homes, the
   right sensor pair, and labelled.
3. If a real closed loop is wanted before a walking robot arrives, a camera that only turns is the cheapest
   one found.
4. If the author wants outdoors: Argoverse 2 for open-loop scoring against labelled movers; HUGSIM as the
   only closed-loop street simulator that might install here. Otherwise skip the whole outdoor family; its
   scale and sensors do not match a 20 cm robot.
5. Do not pursue learned world models, Street View sources, remote laboratories, or block-world games.

## Not checked

- Whether the platform's learner currently runs to completion with `--partial-obs`, and whether any archived
  run used it.
- Byte-identical replay for ViZDoom, CARLA, HUGSIM or any other simulator here. Nothing was run.
- Robot@Home2: logged commands, odometry, sensor rates, camera height, total duration, and the newer version
  that Zenodo mentions.
- Whether the Active Vision Dataset can still be obtained from its authors.
- HUGSIM and UnrealZoo video memory needs; whether either runs headless on this driver.
- Whether CARLA 0.9.16 runs on Ubuntu 24.04, and how a CARLA pedestrian is controlled from Python.
- Craftium's observation and action formats and headless mode (its documentation page returned 404).
- Animal-AI's Linux build, headless mode and action alphabet; the year of its v4.4.0 release.
- MetaDrive's pip package, discrete actions and determinism; the ScenarioNet importer was not opened.
- nuScenes' vehicle-signal contents, its exact terms, and the Waymo dataset's contents.
- Wanderland's simulator code and scene count; UrbanVerse's code release.
- Earth Rovers: cost of using the company's remote robots, control delay, and the licence of the kit.
- Reachy Mini camera figures (from a reseller), its motor step size, and whether its simulated camera renders
  the room. Every price in section 10 is a listing seen today, not a quote.
- The Java version on this workstation; the licence of the Homes of New York and DROID data.
- Robotarium's present state; the remote arm-evaluation service AutoEval (one search returned nothing).
