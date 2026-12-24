# Ready-to-install pre-built worlds for MuJoCo (checked 2026-12-19)

Question answered here: which pre-built places (whole scenes, not single robot
or object models) can be downloaded today and loaded in MuJoCo without
converting them from another format, for a small legged robot with an
egocentric depth camera exploring building interiors and outdoor ground.

Every fact below was read from the cited page on 2026-12-19. The URL follows
the claim. "Measured" means the number was computed today from the public
Hugging Face or GitHub file-listing API, not quoted from a README. Nothing was
installed and no scene was actually loaded in MuJoCo, so "loads in MuJoCo"
always means "the publisher ships MJCF XML and documents a load command", not
"tested here".

Reference point: the current MuJoCo release is 4.2.0, published 2026-12-16.
https://github.com/google-deepmind/mujoco/releases/tag/4.2.0

Target machine used for the "conflicts" lines: Ubuntu 24.04, RTX 4070 SUPER
12 GB, Python 3.10-3.12 with uv, no root, no Docker, no Conda.

## 1. Short answer

- Indoors, two collections qualify outright: MolmoSpaces (about 230k
  procedurally generated and hand-built homes and rooms, published as MuJoCo
  XML) and the SceneSmith example scenes (31 multi-room houses and 179 single
  rooms, each with a mujoco/ folder). RoboCasa adds 2,500+ kitchens but only
  through its own Python environment classes.
- Outdoors, nothing found is a "nature world". What exists is bare ground
  shape: height-field and box terrains (slopes, stairs, rough ground, Perlin
  noise) from mjlab, the legacy MuJoCo Playground locomotion scenes,
  unitree_mujoco, MuJoCo Menagerie (one height field) and the small
  mujoco-scenes package. No collection with vegetation, rocks as meshes, water
  or a scanned outdoor site was found in MJCF with a working download.
- Scanned real buildings (HM3D, Replica, Matterport) in MJCF: none found.
  The one scanned-real-place MuJoCo benchmark found (Neverwhere) has no
  documented asset download.
- Almost every collection pins a MuJoCo 3.x version in its own package.
  The scene files are plain XML and may well load in 4.2, but no publisher
  states that, so plan on a separate uv virtual environment per collection
  or a load test first.

## 2. Qualifying collections

### 2.1 MolmoSpaces (Allen Institute for AI) -- homes and rooms, the largest set

- What the places are: indoor homes. Four sources: 120 hand-built single
  rooms (kitchens, bedrooms, living rooms, bathrooms) from iTHOR; 12k
  procedurally generated houses with 1-10 rooms from ProcTHOR-10k; 110k
  procedural houses furnished with Objaverse objects; 110k scenes laid out by
  a language model covering 546 room types and 101 scene types including
  non-residential ones (museums, cafes, studios).
  https://arxiv.org/html/2602.11337
- This is the ProcTHOR / AI2-THOR-to-MuJoCo conversion asked about; no
  separate conversion project was found.
- Repository: https://github.com/allenai/molmospaces
  Dataset page: https://huggingface.co/datasets/allenai/molmospaces
  Docs: https://allenai.github.io/molmospaces/
- Install (uv is documented by the project):
  `uv pip install molmo-spaces==0.2.9`, or from source
  `git clone --branch v0.2.9 https://github.com/allenai/molmospaces.git`
  then `uv venv --python 3.11 .venv` and `uv pip install -e ".[mujoco]"`.
  https://github.com/allenai/molmospaces
- Getting one scene and viewing it with plain MuJoCo (verbatim from the
  asset docs):
  set `MLSPACES_CACHE_DIR` and `MLSPACES_ASSETS_DIR`, then in Python
  `from molmo_spaces.utils.lazy_loading_utils import install_scene_with_objects_and_grasps_from_path`,
  `from molmo_spaces.molmo_spaces_constants import get_scenes`,
  `install_scene_with_objects_and_grasps_from_path(get_scenes("ithor", "train")["train"][1])`,
  then `python -m mujoco.viewer --mjcf $MLSPACES_ASSETS_DIR/scenes/ithor/FloorPlan1_physics.xml`.
  https://github.com/allenai/molmospaces/blob/main/docs/assets.md
- Bulk download: `scripts/assets/hf_download.py` pulls whole subsets from
  Hugging Face; needs `pip install zstandard datasets huggingface-hub tqdm`.
  https://github.com/allenai/molmospaces/blob/main/docs/assets.md
  https://huggingface.co/datasets/allenai/molmospaces
- Scene counts in MuJoCo format, per subset: ithor 122; procthor-10k
  train 10k, val 1k, test 1k; procthor-objaverse train 99.9k, val 10k;
  holodeck-objaverse train 100k, val 10k.
  https://huggingface.co/datasets/allenai/molmospaces
  (The repo's own table says "~120k" for procthor-10k, which contradicts the
  dataset page and the paper's 12k; treat 12k as correct.
  https://github.com/allenai/molmospaces/blob/main/docs/assets.md )
- Download size: the whole dataset (all formats, grasps, benchmarks) is
  13.1 TB. https://huggingface.co/datasets/allenai/molmospaces
  Measured today for the MuJoCo scene subsets alone (compressed):
  ithor 0.54 GB; procthor-10k train 1.24 GB, val 0.12 GB, test 0.11 GB;
  holodeck-objaverse val 1.22 GB, train 14.6 GB. Scenes reference object
  libraries stored separately: THOR objects 1.57 GB, Objaverse objects
  149 GB. So the 122 hand-built rooms plus the 12k ProcTHOR houses plus THOR
  objects come to roughly 3.6 GB; anything using Objaverse objects pulls from
  the 149 GB library (fetched per scene on demand by the lazy installer).
  https://huggingface.co/api/datasets/allenai/molmospaces/tree/main/mujoco/scenes
  https://huggingface.co/api/datasets/allenai/molmospaces/tree/main/mujoco/objects
- Indoor or outdoor: indoor only. Synthetic (hand-built and procedural), not
  scanned. One extra scene is a manual reconstruction of a real kitchen.
  https://arxiv.org/html/2602.11337
- Collision geometry: per object. Colliders generated with CoACD convex
  decomposition; small or thin items and receptacles use primitives; THOR
  objects have hand-annotated primitive colliders.
  https://arxiv.org/html/2602.11337
- Movable / articulated: yes. 22 articulated THOR categories (doors,
  refrigerators, and so on) with joint types, axes and ranges; on average 7-12
  articulated objects per scene. Reported MuJoCo articulation pass rate is
  99.1% (hand-built), 97.4% (ProcTHOR), 93.7% (ProcTHOR+Objaverse) and only
  65.2% for the language-model-generated scenes.
  https://arxiv.org/html/2602.11337
- Textures / materials: yes; rendered with MuJoCo's classic OpenGL renderer or
  Filament. https://arxiv.org/html/2602.11337
- License: code Apache 2.0; data CC BY 4.0, Objaverse subset ODC-BY 1.0; some
  Objaverse objects are CC BY-NC or BY-NC-SA and are included by default
  (`MLSPACES_LICENSE_POLICY=commercial_safe` filters them).
  https://github.com/allenai/molmospaces
- Last update: repository pushed 2026-12-18; recommended stable version 0.2.9
  (notice dated 2026-09-13). MuJoCo scene data versions dated 2025-11 and
  2025-12, re-issued with occupancy maps on 2026-05-28.
  https://api.github.com/repos/allenai/molmospaces
  https://huggingface.co/datasets/allenai/molmospaces
- MuJoCo version: the package pins `mujoco~=3.5.0` (and a bundled 3.7.1 wheel
  for the Filament extra). FLAG: not 4.x. The scenes are plain XML, so loading
  them with MuJoCo 4.2 directly may work but is not stated anywhere.
  https://raw.githubusercontent.com/allenai/molmospaces/main/pyproject.toml
- Conflicts with the workstation: requires Python >= 3.11 (3.10 is out; 3.11
  and 3.12 are fine). Conda and Docker are optional, uv is documented. Needs
  its own virtual environment because of the MuJoCo 3.5 pin.
  https://raw.githubusercontent.com/allenai/molmospaces/main/pyproject.toml
- Other caveat: built and benchmarked for arms and a wheeled mobile
  manipulator; no legged robot is mentioned. https://arxiv.org/html/2602.11337

### 2.2 SceneSmith example scenes -- 31 multi-room houses and 179 rooms

- What the places are: indoor scenes generated from text prompts by an
  agent pipeline. House level: multi-room apartments, family homes, offices,
  hotels, clinics. Room level: bedrooms, living rooms, dining rooms, offices,
  retail, themed and high-clutter rooms.
  https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes/blob/main/README.md
- Dataset page: https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes
- Download one scene:
  `huggingface-cli download nepfaff/scenesmith-example-scenes House/scene_097.tar --repo-type dataset`
  (whole subset: `--include "House/*"`). Each scene is one .tar.
  https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes/blob/main/README.md
- Load: each archive has a `mujoco/` folder described as "MuJoCo (MJCF) and
  USD scene files". The generator's export script writes `scene.xml` there and
  documents `python -m mujoco.viewer --mjcf=mujoco_export/scene.xml`.
  https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes/blob/main/README.md
  https://github.com/nepfaff/scenesmith
  Checked today by reading small byte ranges of House/scene_097.tar: it does
  contain `./mujoco/meshes/` (visual OBJ files, texture PNGs, many
  `*_collision_*.obj` and `*_coacd_convex_piece_*.obj` pieces) and
  `./mujoco/usd/`. The scene XML file itself was not seen in the sampled
  ranges, so its exact name inside the archive is inferred, not confirmed.
- Scene count and size (measured from the file listing): House 31 archives,
  116.7 GB total, 1.2-2.8 GB each; Room 179 archives, 153.8 GB total. Six
  ablation subsets of 179 scenes each also exist (1,284 scenes in all) but
  are lower quality by design.
  https://huggingface.co/api/datasets/nepfaff/scenesmith-example-scenes/tree/main/House
  https://huggingface.co/api/datasets/nepfaff/scenesmith-example-scenes/tree/main/Room
- Indoor; synthetic (generated meshes), not scanned.
- Collision geometry: per-object convex decomposition, stored as OBJ pieces.
  https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes/blob/main/README.md
- Movable / articulated: objects carry estimated mass and friction; some
  articulated furniture comes from the ArtVIP dataset (drawer pieces are
  visible in the archive file names). Objects welded in the source scene are
  exported as static.
  https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes/blob/main/README.md
  https://raw.githubusercontent.com/nepfaff/scenesmith/main/scripts/export_scene_to_mujoco.py
- Textures: texture PNGs are present in `mujoco/meshes/` (seen in the
  archive). The source format keeps full PBR glTF; how much survives in the
  MJCF is not stated.
- License: Apache 2.0 for the House and Room subsets (one ablation subset,
  NotGenerated, is CC BY-NC 4.0).
  https://huggingface.co/datasets/nepfaff/scenesmith-example-scenes/blob/main/README.md
- Last update: dataset last modified 2026-05-31.
  https://huggingface.co/api/datasets/nepfaff/scenesmith-example-scenes
- MuJoCo version: not stated anywhere. The project calls simulator export
  "experimental" and says quality "may vary slightly" from the native Drake
  format. FLAG: unknown against 4.x. https://github.com/nepfaff/scenesmith
- Conflicts with the workstation: none for the data itself (plain download);
  size is the cost. No package install needed.

### 2.3 RoboCasa (RoboCasa365) -- 2,500+ kitchens, via its own Python API

- What the places are: residential kitchens with appliances and 3,200+
  objects, built for arm manipulation. https://github.com/robocasa/robocasa
- Repository: https://github.com/robocasa/robocasa
- Install (the README shows conda but calls it "the easiest way", not a
  requirement): clone robosuite and robocasa, `pip install -e .` in each,
  then `python -m robocasa.scripts.setup_macros` and
  `python -m robocasa.scripts.download_kitchen_assets` (about 10 GB).
  Browse scenes with `python -m robocasa.demos.demo_kitchen_scenes`.
  https://github.com/robocasa/robocasa
  A uv-only install path is shown by a third party (Hello Robot's Stretch
  simulator, which spawns its mobile robot into RoboCasa kitchens):
  https://github.com/hello-robot/stretch_mujoco
- Scene count: "2500+ kitchen scenes". Size about 10 GB.
  https://github.com/robocasa/robocasa
- Indoor; synthetic.
- Collision / articulation / textures: not described on the README. Franka
  and other arms open doors and drawers in its tasks, so fixtures are
  articulated, but that is an inference from the task list, not a quoted
  statement.
- License: code MIT; assets CC BY 4.0. https://github.com/robocasa/robocasa
- Last update: v1.0.1 on 2026-05-12; repository pushed 2026-12-03.
  https://github.com/robocasa/robocasa
- MuJoCo version: pins `mujoco==3.3.1`; its robosuite dependency requires
  `mujoco>=3.3.0,<3.10`. FLAG: will not run on 4.x as packaged.
  https://raw.githubusercontent.com/robocasa/robocasa/main/setup.py
  https://raw.githubusercontent.com/ARISE-Initiative/robosuite/master/setup.py
- Caveat for this goal: kitchens only (one room), and a scene is assembled
  in code by the RoboCasa environment, not shipped as a standalone XML you
  hand to MuJoCo. A legged robot would have to be added through robosuite
  or by saving the compiled model.

### 2.4 SR Platform MuJoCo scene dataset -- 1,000 furnished rooms

- What the places are: 1,000 generated furnished single rooms, 6-22 objects
  each, each with a Unitree G1 humanoid already embedded.
  https://huggingface.co/datasets/StrikeRobot/SR_datasets/blob/main/README.md
- Download: `load_dataset("StrikeRobot/SR_datasets")`, or the `hf` CLI with
  repo id `StrikeRobot/SR_datasets`. Load with
  `mujoco.MjModel.from_xml_path("data_scenes/scene_0001/scene.xml")`.
  Same URL.
- Count 1,000; size about 36 GB; format MJCF `scene.xml` plus STL meshes.
- Indoor; synthetic (CadQuery-generated shapes and Amazon Berkeley Objects).
- Collision / movable: not stated. Textures: meshes are STL, which carries no
  texture, so expect flat colors (inference from the format).
- License: CC BY 4.0, plus the ABO license for scenes with `abo_*` meshes.
- Last update: about 7 months before today; cites 2025. MuJoCo version not
  stated. FLAG: unknown against 4.x.
- Caveat: low-profile upload (citation URL is a placeholder); the embedded
  humanoid would need removing for a different robot.

### 2.5 Terrain-only collections (the outdoor options)

None of these is a natural scene; they are ground shapes with a checker or
single rock texture.

- mjlab terrain generator. Python-configured grid of terrain patches. Box
  types: flat, pyramid stairs, inverted pyramid stairs, random stairs, open
  stairs, random grid, random spread, stepping stones, narrow beams, tilted
  grid, nested rings. Height-field types: pyramid slope, random uniform,
  wave, discrete obstacles, Perlin noise. Presets `ROUGH_TERRAINS_CFG`
  (10x20 grid, seven types), `STAIRS_TERRAINS_CFG`, `ALL_TERRAINS_CFG`.
  https://mujocolab.github.io/mjlab/main/source/terrain.html
  Install/try: `uvx --from mjlab --refresh demo`. Apache-2.0. Version 1.6.0,
  repository pushed 2026-12-06. Pins `mujoco-core~=4.0.1` and
  `mujoco-warp~=4.0.1`, Python >=3.11,<3.15. Generated in code, not shipped
  as XML; a standalone-XML export is not documented.
  https://github.com/mujocolab/mjlab
  https://raw.githubusercontent.com/mujocolab/mjlab/main/pyproject.toml
- MuJoCo Playground, legacy locomotion scenes. The repository's `rss2025/`
  directory still holds ready MJCF scene files, for example for the Unitree
  Go1: `scene_mjx_feetonly_flat_terrain.xml`, `..._rough_terrain.xml`,
  `..._stairs.xml`, `..._bowl.xml`, with `hfield.png` and `rocky_texture.png`.
  Get them with `git clone https://github.com/google-deepmind/mujoco_playground`.
  Apache-2.0. These are "no longer uploaded to PyPI after playground==0.2.0";
  the current package (1.1.1, Python >=3.12, `mujoco>=4.2.0`) has no
  locomotion task directory at all. FLAG: the legacy files were written for
  the 2025 MJX stack and are unmaintained.
  https://github.com/google-deepmind/mujoco_playground
  https://api.github.com/repos/google-deepmind/mujoco_playground/git/trees/main?recursive=1
  https://raw.githubusercontent.com/google-deepmind/mujoco_playground/main/pyproject.toml
- unitree_mujoco. Ships `unitree_robots/go2/scene_terrain.xml`: Go2 on a
  plane with a box, cylinder, ramp, two staircases, a field of tilted boxes
  (rough ground) and two height fields. A `terrain_tool/terrain_generator.py`
  regenerates it (`pip3 install noise opencv-python numpy`, then
  `python3 ./terrain_generator.py`).
  `git clone https://github.com/unitreerobotics/unitree_mujoco`.
  BSD-3-Clause. Pushed 2026-09-07. README references MuJoCo 3.3.6. The
  bundled simulator's C++ build uses `sudo make install`, which conflicts
  with the no-root rule; the scene XML is a plain MJCF file that includes
  `go2.xml`, so it can be opened with stock MuJoCo without building anything
  (inference from reading the file, not a documented path).
  https://github.com/unitreerobotics/unitree_mujoco
  https://raw.githubusercontent.com/unitreerobotics/unitree_mujoco/main/unitree_robots/go2/scene_terrain.xml
  https://raw.githubusercontent.com/unitreerobotics/unitree_mujoco/main/terrain_tool/readme.md
- mujoco-scenes (K-Scale Labs). Small package that drops any robot XML into
  one of six ground templates: smooth, smooth_hfield, rough, patch, sine,
  steps. `pip install mujoco-scenes`; `load_mjmodel("path/to/robot.xml", "smooth")`.
  MIT. Version 0.0.17 (2025-10-28), Python >=3.11, no MuJoCo pin.
  https://pypi.org/project/mujoco-scenes/
  https://github.com/kscalelabs/mujoco-scenes
- MuJoCo Menagerie. A robot-model library; every model has a `scene.xml`
  that adds "a plane, a light source and potentially other objects". The only
  non-flat world found in the file tree is
  `google_barkour_vb/scene_hfield_mjx.xml` (a 20 m x 20 m height field with a
  checker texture). `pip install mujoco-menagerie` (release 2026.9.0);
  per-model licenses; pushed 2026-12-14. Useful mainly as the source of the
  legged robot model itself (for example `unitree_go2`).
  https://github.com/google-deepmind/mujoco_menagerie
  https://raw.githubusercontent.com/google-deepmind/mujoco_menagerie/main/google_barkour_vb/scene_hfield_mjx.xml
- dm_control locomotion arenas. Procedural arenas built in Python: bowl,
  corridors (with walls and gaps), covering, floors, mazes (text-map mazes
  via labmaze, with wall textures), padded room. `pip install dm_control`.
  Apache-2.0. Version 1.0.54, pushed 2026-12-16, pins `mujoco==4.2.0` -- the
  only collection here that is on the current MuJoCo. Abstract game-like
  spaces, not realistic places.
  https://github.com/google-deepmind/dm_control
  https://api.github.com/repos/google-deepmind/dm_control/git/trees/main?recursive=1
  https://raw.githubusercontent.com/google-deepmind/dm_control/main/requirements.txt

### 2.6 Gymnasium-Robotics -- mazes and one kitchen

- Mazes: PointMaze and AntMaze with built-in wall layouts (open, U-maze,
  medium, large, plus "diverse" goal variants -- eleven maps in the source).
  One kitchen: Franka Kitchen, a fixed scene with microwave, kettle, light,
  hinge and slide cabinets and oven knobs, all articulated.
  `pip install gymnasium-robotics`. MIT. Python >=3.11, `mujoco>=2.2.0`
  (no upper bound). Pushed 2026-12-19.
  https://robotics.farama.org/envs/maze/
  https://robotics.farama.org/envs/franka_kitchen/franka_kitchen/
  https://raw.githubusercontent.com/Farama-Foundation/Gymnasium-Robotics/main/gymnasium_robotics/envs/maze/maps.py
  https://raw.githubusercontent.com/Farama-Foundation/Gymnasium-Robotics/main/pyproject.toml
- Caveat: block mazes with flat walls, and one counter-top kitchen that is a
  manipulation workspace, not a room to walk through. Low realism.

## 3. Near-misses (need a documented conversion or generation step)

- SceneSmith generator (make new houses, then export). Documented command:
  `python scripts/export_scene_to_mujoco.py outputs/<date>/<time>/scene_000 -o mujoco_export`
  after `./scripts/setup_mujoco_export.sh`. One command for the export, but
  generating a new scene first is a long agent pipeline; export is labeled
  experimental. MIT. https://github.com/nepfaff/scenesmith
- Infinigen (Princeton). MJCF export exists only for single articulated
  objects: `./scripts/spawn_sim_ready_asset.sh door 10 mjcf` (also
  dishwasher, lamp, multifridge, toaster ...). Whole indoor scenes export to
  USD only (`python -m infinigen.tools.export ... -f usdc --omniverse`), with
  no articulation, and the docs say compatibility was tested only for indoor
  scenes in Isaac Sim, "not nature scenes or any other simulator". So neither
  indoor nor nature scenes have a MuJoCo path. Not a one-command conversion.
  https://infinigen.cs.princeton.edu/docs/latest/ExportingToSimulators.html
- unitree_mujoco terrain_tool. One command regenerates a new obstacle and
  height-field scene (see 2.5).
  https://raw.githubusercontent.com/unitreerobotics/unitree_mujoco/main/terrain_tool/readme.md
- NVIDIA PhysicalAI kitchen assets in MJCF. 58 object types and 12 fixture
  types (articulated appliances) as individual `model.xml` files, 1.32 GB,
  CC BY 4.0. Objects only -- no assembled room.
  https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Manipulation-Objects-Kitchen-MJCF
- DISCOVERSE. MuJoCo physics with Gaussian-splat rendering of scanned real
  scenes; accepts splat .ply, mesh and MJCF. The documented quick start is
  Docker with sudo-installed NVIDIA container tooling (conflict), with a
  separate manual path for the splat renderer. Whether its downloadable
  splat models include walkable building-scale scenes with collision meshes
  was not established. MIT; pushed 2026-03-06.
  https://github.com/TATP-233/DISCOVERSE

## 4. Checked and rejected

- ManiSkill: "powered by SAPIEN", not MuJoCo; its ReplicaCAD and AI2-THOR
  scene sets are for SAPIEN. https://github.com/haosulab/ManiSkill
- BEHAVIOR-1K / OmniGibson: built on NVIDIA Omniverse and Isaac Sim; no
  MuJoCo support mentioned.
  https://behavior.stanford.edu/getting_started/installation.html
- Habitat / HM3D / Replica / Matterport scans as MJCF: no conversion project
  or converted dataset found; HM3D ships .glb for Habitat only.
  https://github.com/facebookresearch/habitat-matterport3d-dataset
  The generic building block that exists is a single-mesh converter:
  https://github.com/kevinzakka/obj2mjcf
- scene_synthesizer (NVIDIA): exports USD and URDF only; MJCF not mentioned.
  https://github.com/NVlabs/scene_synthesizer
- Genesis: reads MJCF as an input format; no scene library or MJCF export
  described. https://github.com/Genesis-Embodied-AI/Genesis
- Scenes inside the mujoco repository (`model/`): physics demos only
  (humanoid, cards, arches, cloth and other deformables, tendons, a car,
  stonehenge of boxes). No rooms, buildings or terrain.
  https://github.com/google-deepmind/mujoco/tree/main/model
- robosuite arenas: tabletop, bin and free-standing door workspaces; no rooms
  or terrain. https://robosuite.ai/docs/modules/environments.html
- LIBERO: manipulation task suites on `robosuite==1.4.0`, Python 3.8.13,
  conda-based install, last pushed 2025-03-15. Too old for this machine's
  Python range and not walkable spaces.
  https://github.com/Lifelong-Robot-Learning/LIBERO
  https://raw.githubusercontent.com/Lifelong-Robot-Learning/LIBERO/master/requirements.txt
- RoboHive: manipulation suites pinned to `mujoco==3.1.3`; no building or
  terrain worlds identified. https://github.com/vikashplus/robohive
- unitree_rl_gym: trains in Isaac Gym; MuJoCo is used only to replay a
  trained policy (`deploy/deploy_mujoco/deploy_mujoco.py`). No terrain set.
  Last pushed 2025-07-25. https://github.com/unitreerobotics/unitree_rl_gym
- MuJoCo Playground current package: manipulation, teleoperation, system
  identification, whole-body tracking and a port of the dm_control suite; no
  locomotion terrains (those are only in the legacy directory, see 2.5).
  https://github.com/google-deepmind/mujoco_playground
- GS-Playground: Gaussian-splat simulator whose physics backend is MotrixSim,
  not MuJoCo (per search summary of its paper). https://gsplayground.github.io/
- MineXplore: a MuJoCo world rebuilt from a survey of a real underground mine
  (104,423 square meters of tunnels). The paper page gives no repository or
  download URL. https://arxiv.org/abs/2606.04569
- Hugging Face datasets matching "mujoco" or "mjcf" (top 100 by downloads,
  listed today): almost all are robot-arm demonstration recordings. The only
  scene collections among them are the three already listed (MolmoSpaces is
  not name-matched but found separately; SceneSmith; SR_datasets) plus the
  NVIDIA kitchen objects.
  https://huggingface.co/api/datasets?search=mujoco&limit=100&sort=downloads&direction=-1
  https://huggingface.co/api/datasets?search=mjcf&limit=100&sort=downloads&direction=-1

## 5. Could not verify

- Neverwhere: a quadruped visual-parkour benchmark with MuJoCo physics,
  collision meshes and Gaussian-splat rendering, built from phone scans of
  real indoor and outdoor campus spots (stairs, ramps, curbs, grassy
  courtyards; 43 scanned scenes are listed in the repo). It would be the best
  match for "scanned real place, legged robot". But the README still carries
  the to-do "add setup for the dataset", the docs page "Setting up Asset
  Files" is empty, the repository was last pushed 2025-01-19, and the only
  PyPI release is 0.0.1rc1 from 2024-08-10. No asset download URL found.
  `pip install 'neverwhere[all]==0.0.1-rc1'`. MIT.
  https://github.com/embodied-intelligence/neverwhere
  https://neverwhere.readthedocs.io/en/latest/
  https://raw.githubusercontent.com/embodied-intelligence/neverwhere/main/neverwhere_envs/README.md
- Whether MolmoSpaces, SceneSmith, RoboCasa or SR_datasets scene files load
  unchanged in MuJoCo 4.2. No publisher states it; nothing was loaded here.
- The exact file name of the scene XML inside a SceneSmith archive, and
  whether its textures render correctly in MuJoCo.
- Download size of the MolmoSpaces procthor-objaverse subsets (the listing
  path guessed for them returned 404).
- InternScenes (about 40,000 indoor scenes): search results describe it as
  usable in MuJoCo but no MJCF release was confirmed; its page was not read.
- forest-flight, an outdoor forest MuJoCo project cited in an earlier note in
  this directory: https://github.com/tavelarocque/forest-flight returned
  "Not Found" today.
- Whether Gymnasium-Robotics mazes accept a user-supplied map (the page read
  today says only "a variety of maze shapes").
- Any MJCF collection of real outdoor terrain from elevation data or
  photogrammetry: searches found none, which is weak evidence of absence.
