# Fact-check of 33 surveyed environments for egocentric perception experiments (third batch)

Checked on 2026-12-15.

## What this file is

Earlier survey files in this folder list candidate environments for testing a learner that sees the world
from its own moving viewpoint: simulators, scene datasets, recorded sensor datasets, reconstruction tools and
small legged robots. This file re-checks the claims made about 33 of those candidates against primary sources
(the project's own repository, release feed, documentation, package index entry or licence text), and against
the workstation the experiments must run on. Each candidate keeps the id it was given in the survey list
(E3, E6, ... E99) and its name.

The workstation, read directly today: Ubuntu 24.04.5, glibc 2.39, one NVIDIA GeForce RTX 4070 SUPER with
12 GB of video memory, NVIDIA driver 580.178.04, 902 GB free on the home disk, no root access, no Docker and
no Conda. Nothing was installed, downloaded as a dataset, or run as a simulator: "runs here" below is a
judgement from published requirements plus what is present on the machine, never a test run.

Verdict words used in the table:

- holds: every claim that was re-checked matched the primary source.
- holds-with-corrections: the overall picture is right, but at least one stated fact was wrong or out of date.
- unreliable: the claims should not be used. No candidate in this batch earned this verdict.

## Corrections that change a decision

1. ManiSkill 3 (E15). The survey said a 2026 preprint reports run-to-run variation in ManiSkill's
   graphics-card physics. The preprint (GPUSimBench, arXiv 2607.13059) reports the opposite for ManiSkill:
   run-to-run variability 0.00 cm, absent. What it found is that parallel copies of the same environment inside
   one batch drift apart (4.76 cm). A single environment replayed twice matched. The same paper found MuJoCo
   Warp (the graphics-card version of MuJoCo) varies both ways, and found MJX and Genesis vary in neither.
2. MuJoCo on the processor (E33). Three open points are now settled. MuJoCo's own documentation says "MuJoCo
   simulations are deterministic" and that batched simulation is "bit-identical to a serial loop ... at any
   thread count". Rays cast with mj_ray and mj_multiRay hit the true triangles of a mesh, not its convex hull
   (read in the engine source), so a simulated lidar sees the real scanned surface even though collisions use
   the hull. Python 3.10 support was removed in MuJoCo 4.0.0; the package now requires Python 3.11 or newer,
   so the platform must use Python 3.12 here.
3. NVIDIA Isaac Sim and Isaac Lab (E21). "Blocked" is too strong, and it merges two different products. For
   Isaac Sim the page lists 16 GB as the minimum tier and driver 595.58.03 as the version it was tested on;
   its only sentence about smaller cards is that they "may be insufficient to run a complex scene rendering
   more than 16MP per frame". Isaac Lab 3.0 installs and runs without Isaac Sim on the Newton physics engine,
   and its documentation says Isaac Sim's workstation memory requirements "do not apply to a Newton-only
   installation". Isaac Sim stays below published minimum; Isaac Lab without Isaac Sim is untested, not blocked.
4. HD-EPIC kitchen recordings (E84). The survey could not confirm licence or download. Both are now confirmed:
   Creative Commons Attribution 4.0, open download from the University of Bristol data repository, 2.3 TiB in
   full, and the raw glasses files are included. The videos alone are 115.5 GB.
5. OpenLORIS-Scene (E69). Access, licence and size were all out of date. The data moved to Hugging Face
   (no form, not gated), the licence is Creative Commons Attribution-NoDerivatives 4.0, and the ROS bags are
   about 88 GB compressed (284 GB unpacked), not 207 GB.
6. Habitat-GS (E9). The code is not under a standard open-source licence: it uses a "Project Registration
   License v1.0", free without registration for academic, educational, evaluation or personal use, and
   requiring a registration form (organisation, contact name and email, project name) before any use inside an
   organisation's project. The scene download is 97.5 GB in total, not 27 GB. The paper calls the non-synthetic
   scenes "real-world reconstructed", which partly answers the open question about their origin.
7. ScanNet++ (E54) and Matterport3D (E3, E18). Both gates are stricter than "apply and wait". ScanNet++ needs
   handwritten signatures from the requester and a supervisor, and lets an applicant without a supervisor
   apply only as an "established researcher with a publicly verifiable research profile". Matterport3D is
   licensed for "non-commercial academic use only" and the form asks for an academic institution and a
   principal investigator.
8. Mini Pupper vendor simulation (E30). The default world is not a house. It is one small room of brick wall
   segments with no furniture, plus two loose 1 kg bodies (a box and a cylinder) that physics can move. And a
   route without root exists on paper: the conda channel RoboStack still publishes ROS 2 Humble with the
   Gazebo Classic packages this simulation depends on (uploads dated 2026-12-06). Untested.
9. RTAB-Map (E42). The survey found no way to run the desktop library here without root. One exists on paper:
   RoboStack publishes rtabmap 0.23.14 for Linux (uploads 2026-11-20 and 2026-12-06), installable into a user
   folder with the single-file tools pixi or micromamba. Untested.
10. GS-Playground (part of E51). The survey said no code was released. A public preview repository now exists
    (MIT licence, 25 commits, colour and depth from batched splat rendering, Unitree Go2 and G1 configurations).
    It is a preview: the full simulator interface, the lidar modules and the benchmark are listed as coming.
11. gsplat lidar (E39). The spinning-lidar camera model is on the development branch only. The newest release
    on the package index is 1.5.3 from 2025-07-04, which predates it, so the lidar path needs an install from
    the git repository. Open3D is at 0.20.0 (September 2026), not 0.19.0.
12. Genesis World (E36). The latest release is 1.5.1 (2026-12-11), not 1.2.1. The splat renderer plug-in is a
    separate binary wheel (gs-nyx-plugin 0.1.10) that pins Genesis World 1.4.x, needs a graphics card with
    Vulkan ray-tracing extensions, has no processor fallback, and whose headless instructions use sudo apt.

## Summary table

"Runs here" means on the workstation described above, without root.

| id | name | verdict | runs here | what was checked | what was wrong, with the corrected fact | could not be checked |
|----|------|---------|-----------|------------------|------------------------------------------|----------------------|
| E3 | Matterport3D | holds-with-corrections | data only; gated, academic-only | counts, request process, licence text, download script, repository feed | Terms are "non-commercial academic use only" and the form asks for academic institution and principal investigator; the repository says to sign with an institutional email address. Repository last changed 2025-11-03 (the web page's last dated entry is 2018-06-29). Python 2.7 is not installed here. | whether requests are still answered |
| E6 | ReplicaCAD | holds-with-corrections | yes (data; not loaded) | dataset page, Hugging Face card, ManiSkill scene page | Hugging Face shows 157 MB, not 123 MB. Its first host, Habitat-Sim, is no longer maintained by Meta after v0.3.4 (2026-05-07). | nothing material |
| E9 | Habitat-GS | holds-with-corrections | unknown | README, licence file, paper, scene dataset card, commit feed, local headers | Code licence is Project Registration License v1.0, not a standard licence. Scene dataset is 97.5 GB in total. Paper calls the non-InteriorGS scenes "real-world reconstructed". Documented build turns the Bullet physics engine off. | video memory need; whether the source build succeeds without root; capture device of the real scenes |
| E12 | AI2-THOR | holds | unknown | release feed, package index, documentation, platform check code, local Vulkan loader | Nothing wrong. Added: the off-screen mode's only pre-flight check is finding the Vulkan library, which passes here. | whether the 2022 Unity build renders with driver 580; reproducibility; object-type count |
| E15 | ManiSkill 3 on SAPIEN | holds-with-corrections | yes (not run) | release feeds, wheels, install guide, sensor, robot, scene and seeding pages, the cited preprint, local Vulkan files | The cited preprint reports NO run-to-run variation for ManiSkill; it reports drift between parallel copies in one batch. The sensors page lists only a camera sensor and does not mention active stereo depth. No commit since 2026-08-02. | active stereo depth; byte-identical image output |
| E18 | Matterport3D Simulator | holds | no | README, release and commit feeds, local build headers | Nothing wrong. Added: the non-Docker build needs development packages (jsoncpp, glm, epoxy, OSMesa headers) that are absent here and come from apt. | nothing material |
| E21 | NVIDIA Isaac Sim 6.2 and Isaac Lab 3.0 | holds-with-corrections | Isaac Sim: below published minimum; Isaac Lab on Newton: unknown | requirements pages (6.2 and 5.1.0), pip install page, Isaac Lab install and reproducibility pages, lidar and splat pages, release feeds, package index | Driver 595.58.03 is the tested version, not a stated minimum. Isaac Lab runs without Isaac Sim and is exempt from its memory requirements. Isaac Sim 6.2.0 is dated 2026-10-13/14; a 7.0.0 alpha exists. | whether either product starts on 12 GB and driver 580; legged task list for 3.0; licence of the example splat scenes |
| E24 | Gazebo (Jetty, Harmonic, Ionic) | holds-with-corrections | yes-with-effort (untested) | release table, install page, conda package index, Python interface pages, headless rendering page | The Python interface is wider than a test fixture: the transport library has Python bindings that subscribe to topics and call services. Sensor data still arrives by callback on other threads. | graphics-card rendering from a conda environment; reproducibility |
| E27 | PyBullet | holds-with-corrections | yes | package index, conda index, repository README, local headers | Python 3.12 does not need a source build: conda-forge has ready builds for Python 3.12 to 3.14 (2026-11-21). Python headers are also present here if a pip source build is preferred. | determinism statement; capability list (secondary sources only) |
| E30 | MangDang Mini Pupper vendor simulation | holds-with-corrections | no as shipped; possible through RoboStack (untested) | robot description file, world file, launch file, package manifest, installer, branches, conda index | Default world is a small walled room with two loose 1 kg bodies, not a house, so some pushable content exists. A rootless route exists on paper (RoboStack Humble plus Gazebo Classic 11). | whether the RoboStack route works; whether the 450 g robot can move 1 kg bodies |
| E33 | Scanned mesh inside MuJoCo (processor) | holds-with-corrections | yes (Python 3.12) | release feed, package index, changelog, simulation and Python pages, ray-casting source | Requires Python 3.11 or newer. Determinism is stated by MuJoCo itself. Rays hit true mesh triangles. 4.0.0 is dated 2026-11-06 on the package index and 2026-11-07 on GitHub. | manual-work estimate; tick cost in a scanned room; whether the signed-distance collision option suits a room scan |
| E36 | Genesis World with Nyx renderer | holds-with-corrections | Genesis: yes (not run); Nyx: unknown | package index, release feed, README, Nyx pages and repository, local libraries | Latest release is 1.5.1. Nyx is a separate binary wheel pinned to Genesis World 1.4.x with stated requirements (see notes). | Nyx licence; depth or lidar from a splat; determinism; video memory |
| E39 | Build-it-yourself floating sensor (Open3D, optional gsplat) | holds-with-corrections | yes (not run) | package index for both, Open3D class reference, gsplat README and reference, local CUDA toolkit | Open3D is at 0.20.0. gsplat's lidar model is unreleased (development branch only). gsplat's last commit on its main branch is 2026-09-19, not 2026-12-03. | byte-identical ray casting; a push on 2026-12-03 to another branch |
| E42 | RTAB-Map | holds-with-corrections | yes-with-effort (untested) | release feed, app listing, licence file, conda indexes | A rootless Linux route exists: RoboStack packages 0.23.14. No conda-forge package and no AppImage. | whether the database holds the raw stream; the robot-as-scanner route |
| E45 | DISCOVERSE | holds | unknown (not tried) | README, commit and release feeds | Nothing wrong. Added: last commit 2026-02-24; nothing since. | whether it installs without Conda |
| E48 | RoboGSim | holds | no (no code) | project page, search | Nothing wrong: the page's "Github" link points back to the project page. | nothing material |
| E51 | Other 2026 splat simulators | holds-with-corrections | no first choice; GS-Playground preview: unknown | four repositories or pages, commit feeds | GS-Playground now has a public preview repository. ReaDy-Go's last commit is 2026-09-04. | commit date of the GS-Playground preview |
| E54 | ScanNet++ | holds-with-corrections | data only; gated | documentation, changelog, terms of use text | Access is stricter than stated: handwritten signatures, supervisor signature, independent applicants must be established researchers. | nothing material |
| E57 | InteriorGS | holds | data only; gated | dataset card | Nothing wrong. Added: 43.8 GB; made by rendering handcrafted interiors. | the terms text |
| E60 | SCAND | holds | yes (reader); size unknown | project page, paper sensor table, reader package | Nothing wrong. | licence and total size (the repository refuses automated readers); whether depth is recorded |
| E63 | Combined navigation collections (GNM, ViNT, NoMaD) | holds-with-corrections | yes | repository page, release and commit feeds | The repository has one release (2023-10-06). Last commit 2024-09-15: dormant. | nothing material |
| E66 | CODa | holds | yes (reader); size unknown | project page, paper abstract | Nothing wrong. Added: version 2 is dated December 2023. | dataset size; which classes move; commands |
| E69 | OpenLORIS-Scene | holds-with-corrections | yes | dataset page, download page, Hugging Face card, commit feed | Hosted on Hugging Face, no form, not gated. Licence CC BY-ND 4.0. About 88 GB compressed. Lidar covers 270 degrees except in the market. | nothing material |
| E72 | TUM RGB-D | holds | yes | dataset and download pages | Nothing wrong. | robot odometry in the files |
| E75 | Announced but not available (LynxScenes, R-KNav, CoEgoGuide) | holds | no (not released) | two paper pages, sample card | Nothing wrong. Added: R-KNav also mentions a 300-hour sample. | release dates |
| E78 | Aria Everyday Activities | holds | yes | dataset page, licence, Hugging Face card, reader package | Nothing wrong. | total size |
| E81 | Ego4D | holds | yes-with-effort (size, licence) | documentation pages, tool package | Nothing wrong. | licence terms text |
| E84 | HD-EPIC | holds-with-corrections | yes for videos (115.5 GB) | project page, annotations repository, university data repository | Licence is CC BY 4.0, download is open, raw files are released. | nothing material |
| E87 | BabyView | holds | no (access) | dataset and access pages, Databrary guide | Nothing wrong. Confirmed: people without an institution cannot be authorised. | terms of the inertial files |
| E90 | Xperience-10M | holds-with-corrections | no (gate and size) | dataset card | The file listing shows 31.9 TB while the description says about 1 PB. A separate sample repository exists. | sample size and gating |
| E93 | MangDang Mini Pupper 2 and 2 Pro | holds-with-corrections | hardware; PC side yes-with-effort | store feed, vendor repository, forum thread, launch article | The launch article lists support for the OAK-D Lite stereo depth camera. Mini Pupper 4 is at pre-order, not shipping. | battery life; current depth-camera support |
| E96 | Petoi Bittle X V2 | holds | yes, but unsuitable | specification page, store feed | Nothing wrong. | community robot description file |
| E99 | Hiwonder MechDog | holds | yes, but unsuitable | store feed | Nothing wrong. | stock status |

## Notes per candidate

Each note gives the confirmed facts first, then corrections, then what stayed unchecked, then the sources.

### E3 Matterport3D

- Confirmed: 90 buildings, 10,800 panoramic views, 194,400 colour-and-depth images. Access is by signing a
  terms-of-use form and emailing it to the maintainers. Habitat-Sim's dataset notes say the official download
  script "requires python 2.7 to run".
- Correction, licence: the terms are a "Matterport End User License Agreement for Academic Use of Model Data",
  last updated 2017-08-29. The data is "for non-commercial academic use only". The agreement makes the
  recipient provide "name, email address and academic institution", and the signature block asks for a
  principal investigator and affiliation. The repository README adds "using your institutional email address".
  A person without an academic institution may not qualify.
- Correction, maintenance: the web page's only dated entry is 2018-06-29, as the survey said, but the
  repository README was edited on 2025-11-03 and 2023-11-14, so the request process is still being tended.
- Local fact: no Python 2 interpreter is installed (only 3.10 to 3.13), so the official script cannot run as is.
- Not checked: whether requests are answered in 2026.
- Sources: https://niessner.github.io/Matterport/ ; https://raw.githubusercontent.com/niessner/Matterport/master/README.md ;
  http://kaldir.vc.cit.tum.de/matterport/MP_TOS.pdf ; https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/DATASETS.md ;
  https://github.com/niessner/Matterport/commits.atom

### E6 ReplicaCAD

- Confirmed: an artist recreation of the scanned "FRL apartment" from the Replica dataset; 6 emptied room
  shells and 84 (of 105) furniture rearrangements; articulated furniture and doors; 90+ loose objects;
  Creative Commons Attribution 4.0; open on Hugging Face (not gated); listed as a ManiSkill scene.
- Correction: Hugging Face reports 157 MB for the interactive version, not 123 MB.
- Context: Habitat-Sim's README now carries a notice that beyond v0.3.4 (2026-05-07) the project "is no longer
  receiving official active development or maintenance by Meta internal teams". ManiSkill is the maintained host.
- Sources: https://aihabitat.org/datasets/replica_cad/ ; https://huggingface.co/datasets/ai-habitat/ReplicaCAD_dataset ;
  https://maniskill.readthedocs.io/en/latest/user_guide/datasets/scenes.html ;
  https://raw.githubusercontent.com/facebookresearch/habitat-sim/main/README.md

### E9 Habitat-GS

- Confirmed: an extension of Habitat-Sim that renders Gaussian-splat scenes and adds animated splat people;
  accepted at ECCV 2026 (arXiv 2604.12626, revised 2026-09-12); latest commit 2026-12-12; build from source in
  a Conda environment with Python 3.12; 129 scenes (65 reconstructed by the authors, 64 from InteriorGS);
  colour and depth output; the animated people need SMPL-X body model files that are not included; no
  determinism statement anywhere.
- Correction, licence: the code licence is "Project Registration License (PRL) v1.0", copyright ZJU3DV Group
  at Zhejiang University. Use "solely for academic research, education, evaluation, or personal purposes" is
  free and needs no registration. Use by "a company, organization, or other entity" as part of any project,
  commercial or not, must be registered first through a web form that asks for the organisation, a contact
  name and email, the project name and a description.
- Correction, size: the Hugging Face scene dataset is 97.5 GB in total. The README's "about 27 GB" covers the
  splat scenes alone.
- Correction, scene origin: the dataset card does not say how the 65 author-made scenes were captured, but the
  paper says it combines InteriorGS "with additional real-world reconstructed GS scenes in a 4:1 ratio,
  yielding 120 scenes". So the paper does call them reconstructions of real places. The capture device is not
  named, and the paper's count (120 at 4:1) does not match the dataset card (65 plus 64).
- Licence caution: the dataset card is tagged Apache 2.0, yet 64 of its scenes come from InteriorGS, which is
  distributed under its own gated terms of use. The two do not obviously agree.
- Added: the documented build command sets HABITAT_WITH_BULLET=OFF, so rigid-body physics (pushable objects)
  is off unless turned on. PyTorch is installed from the CUDA 12.1 wheel index. The paper reports more than 50
  frames per second for medium scenes with one or two people, and that video memory grows roughly linearly with
  the number of Gaussians.
- Local facts: the OpenGL, EGL and X11 development headers are absent here (no /usr/include/EGL/egl.h,
  GL/gl.h or X11/Xlib.h), which confirms the "missing header" obstacle for a source build. Python headers are
  present. conda-forge publishes those headers (libegl-devel, libgl-devel, xorg-libx11), so a build inside a
  user-space conda-style environment is plausible but unproven. The README lists no apt or sudo step.
- Not checked: video memory need; whether the build succeeds here.
- Sources: https://raw.githubusercontent.com/zju3dv/habitat-gs/main/README.md ;
  https://raw.githubusercontent.com/zju3dv/habitat-gs/main/LICENSE ; https://huggingface.co/datasets/RukawaY/gs_scenes ;
  https://arxiv.org/abs/2604.12626 ; https://arxiv.org/html/2604.12626v2 ; https://github.com/zju3dv/habitat-gs/commits.atom

### E12 AI2-THOR (iTHOR, RoboTHOR, ProcTHOR, ArchitecTHOR)

- Confirmed: tag 6.0.0 on 2024-04-05; package index still at 5.0.0 (uploaded 2022-12-13); last commit
  2025-05-29. Defaults: move 0.25 m, rotate 90 degrees, snap to grid on. Depth and instance segmentation are
  off by default and can be turned on. Agents include a LoCoBot, a drone and an arm. The documentation has no
  sentence on determinism or reproducibility.
- Added: the standard Linux mode needs "an X server with GLX module enabled". The off-screen mode
  ("CloudRendering") validates only that the Vulkan library can be found, with the message "CloudRendering
  requires libvulkan1"; that lookup succeeds on this workstation (libvulkan.so.1 is found). The first run
  downloads about 500 MB to the home folder.
- Added: the 6.0.0 tag was cut from a branch named "physics-det-new-cam-adjust", which suggests work on
  physics determinism, but no documentation states a guarantee.
- Not checked: whether the Unity build from 2022 actually renders under driver 580; the count of 125 object
  types; anything about byte-identical replay.
- Sources: https://github.com/allenai/ai2thor/releases.atom ; https://pypi.org/pypi/ai2thor/json ;
  https://ai2thor.allenai.org/ithor/documentation/ ; https://ai2thor.allenai.org/ithor/documentation/initialization/ ;
  https://raw.githubusercontent.com/allenai/ai2thor/main/ai2thor/platform.py ;
  https://raw.githubusercontent.com/allenai/ai2thor/main/README.md

### E15 ManiSkill 3 on SAPIEN

- Confirmed: v3.0.1 on 2026-04-21; last commit 2026-08-02; SAPIEN 3.0.3 on 2026-03-10 with Linux wheels for
  Python 3.10 to 3.14 (needs glibc 2.28 or newer; this machine has 2.39); pip install; assets under CC BY-NC
  4.0; "30,000+ FPS on a 4090 GPU" for colour, depth and segmentation; scenes ReplicaCAD, AI2-THOR and
  RoboCasa; quadrupeds ANYmal C and Unitree Go2, humanoids Unitree H1 and G1; seeding is documented, physics
  determinism is not.
- Correction, determinism: the survey said a 2026 preprint "reports run-to-run variation in the graphics-card
  physics mode". The preprint tested ManiSkill v3.0.0b22 and reports for it "Parallel Variability present;
  Run-to-Run Variability absent" (4.76 cm between parallel copies, 0.00 cm between repeated runs), and
  attributes the parallel drift to the PhysX engine. For a single environment this is evidence for, not
  against, repeatable stepping. It says nothing about images.
- Correction, sensors: the sensors page says "At the moment there is only the Camera sensor type" and does not
  mention simulated active stereo depth. That claim is unconfirmed, not refuted.
- Correction, maintenance: no commit on the main branch since 2026-08-02, more than four months. "Active" is
  generous; SAPIEN still publishes nightly builds (2026-12-11).
- Local facts: the three files the install guide names are present, with one difference in location: the
  NVIDIA Vulkan driver file is in /etc/vulkan/icd.d/ (the guide names /usr/share/vulkan/icd.d/; the Vulkan
  loader reads both). The EGL vendor file and the NVIDIA layer file are where the guide expects them.
- Sources: https://github.com/haosulab/ManiSkill/releases.atom ; https://pypi.org/pypi/sapien/json ;
  https://maniskill.readthedocs.io/en/latest/user_guide/getting_started/installation.html ;
  https://maniskill.readthedocs.io/en/latest/user_guide/concepts/sensors.html ;
  https://maniskill.readthedocs.io/en/latest/user_guide/concepts/rng.html ;
  https://maniskill.readthedocs.io/en/latest/robots/index.html ; https://arxiv.org/html/2607.13059v1

### E18 Matterport3D Simulator

- Confirmed: only release v0.1 (2018-10-05); last commit 2021-09-08; Docker image on Ubuntu 18.04; Python
  bindings; the agent hops between capture points about 2.25 m apart; colour and depth; "around 1000 fps ...
  at 640x480 ... using a Titan X GPU"; code MIT; data under the Matterport3D terms (see E3).
- Added: a build without Docker is described as possible but "not the recommended approach", and lists apt
  development packages (jsoncpp, epoxy, glm, OSMesa, GLEW). Their headers are absent here, so the no-root rule
  blocks that route in practice.
- Sources: https://raw.githubusercontent.com/peteanderson80/Matterport3DSimulator/master/README.md ;
  https://github.com/peteanderson80/Matterport3DSimulator/releases.atom ;
  https://github.com/peteanderson80/Matterport3DSimulator/commits.atom

### E21 NVIDIA Isaac Sim 6.2 and Isaac Lab 3.0

- Confirmed: Isaac Sim's minimum tier is a GeForce RTX 4080 with 16 GB; listed Linux driver 595.58.03;
  Ubuntu 22.04 support deprecated; pip install needs Python 3.12 and glibc 2.35 or newer, from
  pypi.nvidia.com, with a licence prompt at first import (or the environment variable OMNI_KIT_ACCEPT_EULA);
  lidar profiles for Ouster, SICK and HESAI with material response; four example splat scenes on Hugging Face;
  Isaac Lab v3.0.0 released 2026-10-20 (the year is confirmed); the older Isaac Sim 5.1.0 lists driver
  580.65.06 and the same 16 GB.
- Correction, how hard the requirements are: the page says the listed driver versions are the ones Isaac Sim
  was tested on, and it does not state a minimum. Its only sentence on smaller cards is "GPUs with less than
  16GB VRAM may be insufficient to run a complex scene rendering more than 16MP per frame". So this
  workstation is below the published minimum tier and on an untested driver, which is a strong warning, not a
  documented refusal to start.
- Correction, Isaac Lab is separable: Isaac Lab 3.0 "installs Newton by default" and "the standard
  installation runs without Isaac Sim". Its page says Isaac Sim's workstation memory requirements "do not
  apply to a Newton-only installation" and that headless Newton simulation does not need ray-tracing
  hardware. It is installed with uv (already on this machine) from a published wheel for Python 3.12. It
  still lists driver 595.58.03 for Linux. Its default software stack uses CUDA 13, and NVIDIA's CUDA notes
  give the CUDA 13 driver floor as 580 (580.126.20 for the third 13.0 update), which driver 580.178.04
  meets. That driver floor was read from a search summary of NVIDIA's release notes, not from the notes
  themselves, so treat it as medium confidence. Whether cameras render usefully in that mode on 12 GB is
  untested.
- Correction, dates and versions: Isaac Sim 6.2.0 was uploaded to the package index on 2026-10-13 and tagged
  on GitHub on 2026-10-14. A 7.0.0 alpha was tagged on 2026-09-18. Isaac Lab's documentation already lists a
  3.1.0 release branch.
- Correction, licence: the Isaac Sim GitHub repository is Apache 2.0, while the package index entry for the
  pip wheel says "NVIDIA Proprietary Software" and the wheel asks for licence acceptance. Isaac Lab is BSD
  3-Clause.
- Added, reproducibility: PhysX gives "identical results for scenes with rigid bodies and articulations" on
  the same hardware and version; Newton has a deterministic mode ("run_to_run" on one card, "gpu_to_gpu"
  across cards) that costs memory and speed; images need a separate "--deterministic" flag, without which "a
  tiled camera can render a few pixels differently from identical simulation state". The independent
  preprint cited under E15 found Isaac Lab v2.2.1 repeatable run to run.
- Not checked: whether either product starts here; the legged velocity-tracking task list for 3.0 (the
  page's task list did not load); the licence of the example splat scenes; whether lidar or depth sensors see
  a splat scene (the splat page covers cameras only).
- Sources: https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html ;
  https://docs.isaacsim.omniverse.nvidia.com/5.1.0/installation/requirements.html ;
  https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_python.html ;
  https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html ;
  https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/reproducibility.html ;
  https://docs.isaacsim.omniverse.nvidia.com/latest/sensors/isaacsim_sensors_rtx_lidar.html ;
  https://docs.isaacsim.omniverse.nvidia.com/latest/assets/usd_assets_nurec.html ;
  https://github.com/isaac-sim/IsaacSim/releases.atom ; https://github.com/isaac-sim/IsaacLab/releases.atom ;
  https://pypi.org/pypi/isaacsim/json ; https://raw.githubusercontent.com/isaac-sim/IsaacSim/main/README.md ;
  https://docs.nvidia.com/cuda/archive/13.0.3/cuda-toolkit-release-notes/index.html

### E24 Gazebo (Jetty, Harmonic, Ionic)

- Confirmed: Jetty September 2025 to May 2031 (long-term); Harmonic to May 2029; Ionic to December 2026 (the
  table already marks it end of life); next release planned March 2027. The official install page covers apt
  and source builds only. conda-forge carries a gz-jetty package and gz-sim 10.7.0 built for Python 3.11 to
  3.15 on Linux. pixi (a single user-space program, not installed here) is at 0.86.0. Headless rendering uses
  EGL and needs the ogre2 render engine. RoboStack publishes the ROS 2 Jazzy bridge packages.
- Correction, Python interface: the survey said the Python interface is "limited to a test fixture". The
  transport library also has Python bindings: a Python node can subscribe to a topic with a callback and can
  call services with a timeout, and Python system plug-ins can run inside the simulator. The useful part of
  the claim stands: sensor messages arrive by callback on separate threads, and no synchronous "step and read
  this frame" call is documented, so byte-identical replay remains doubtful.
- Not checked: graphics-card rendering from inside a conda-style environment; any determinism statement.
- Sources: https://gazebosim.org/docs/all/releases/ ; https://gazebosim.org/docs/latest/install/ ;
  https://discourse.openrobotics.org/t/gazebo-jetty-conda-forge-packages-are-available/50596 ;
  https://api.anaconda.org/package/conda-forge/gz-sim ; https://gazebosim.org/api/sim/10/python_interfaces.html ;
  https://gazebosim.org/api/transport/15/python.html ; https://gazebosim.org/api/sim/10/headless_rendering.html

### E27 PyBullet

- Confirmed: 3.2.7 on 2025-01-30, previous 3.2.6 on 2023-11-28; ready wheels on the package index stop at
  Python 3.11; zlib licence; the README says the issue tracker "was flooded with support questions and is
  closed until it is cleaned up". The repository's last commits (2026-10-09) are README edits.
- Correction: Python 3.12 does not require a source build. conda-forge publishes PyBullet builds for Python
  3.12, 3.13 and 3.14 on Linux (newest upload 2026-11-21). A pip source build is also feasible here because
  the compiler and the Python headers are both present. The simplest route is the Python 3.10 wheel.
- Not checked against a primary source: ray-test lidar, the software camera, URDF loading and determinism.
  Secondary sources agree on the first three.
- Sources: https://pypi.org/pypi/pybullet/json ; https://api.anaconda.org/package/conda-forge/pybullet ;
  https://raw.githubusercontent.com/bulletphysics/bullet3/master/README.md ; https://github.com/bulletphysics/bullet3/commits.atom

### E30 MangDang Mini Pupper vendor simulation

- Confirmed from the vendor's files: 2-D lidar with 1040 samples, 30 Hz, 0.2 to 50 m, Gaussian noise 0.004;
  inertial sensor at 50 Hz; colour camera 640x480 at 30 Hz; no depth camera; odometry from a ground-truth pose
  plug-in; 12 revolute joints; Gazebo Classic dependencies (gazebo_ros, gazebo_plugins, gazebo_ros2_control);
  an installer that runs sudo apt; Apache 2.0; last commit on the Humble branch 2026-05-30. Gazebo Classic was
  declared end of life in a post dated 2025-02-03.
- Correction, the world: mini_pupper_home.world is not a house. It contains one static model named
  "simple_small_room" built from nine brick-textured wall boxes, no furniture, and two bodies that are not
  marked static: a 0.4 m box and a cylinder of radius 0.3 m, 1 kg each. Physics steps at 0.001 s. So the
  claim "dynamic content: none documented" is wrong in a small way: two pushable bodies ship in the default
  world. Nothing moves on its own.
- Correction, running it here: a route without root exists on paper. RoboStack's ROS 2 Humble channel still
  publishes gazebo_ros, gazebo_plugins, gazebo_ros2_control and ros2_controllers for Linux (uploads dated
  2026-12-06), and conda-forge publishes Gazebo Classic 11.15.1 (2026-11-22). These install into a user
  folder with pixi or micromamba. Nobody has tried it here, and it would still be a wall-clock, message-passing
  simulator on a retired engine.
- Added: the vendor guide's launch command names a package "mini_pupper_gazebo", while the repository's
  package is "mini_pupper_simulation"; the guide and the code are out of step. The Jazzy branch (last updated
  2026-10-23) also has a mini_pupper_simulation folder, but its README names no simulator.
- Sources: https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_description/urdf/mini_pupper_2/mini_pupper_description.urdf.xacro ;
  https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_simulation/worlds/mini_pupper_home.world ;
  https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/pc_install.sh ;
  https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/mini_pupper_simulation/package.xml ;
  https://github.com/mangdangroboticsclub/mini_pupper_ros/branches/all ;
  https://api.anaconda.org/package/robostack-humble/ros-humble-gazebo-ros2-control ;
  https://api.anaconda.org/package/conda-forge/gazebo ;
  https://discourse.openrobotics.org/t/gazebo-classic-11-has-reached-end-of-life/48458

### E33 Scanned mesh inside MuJoCo (processor)

- Confirmed: 4.1.0 released 2026-12-01; commits on 2026-12-14; pip install; Apache 2.0; one material per
  mesh (the reason the obj2mjcf tool exists); mesh collisions use the convex hull (secondary sources; the
  engine's own XML reference was not re-read).
- Correction, Python version: "Removed support for Python 3.10" in 4.0.0. The package index entry requires
  Python 3.11 or newer. Python 3.11, 3.12 and 3.13 are all present here.
- Correction, determinism: MuJoCo's simulation page states "MuJoCo simulations are deterministic", and for
  the batched interface "Results are bit-identical to a serial loop over one mjData per simulation, at any
  thread count". It adds that warm-starting matters "if perfect numerical reproducibility is required". No
  promise across different machines or compilers was found.
- Correction, rays: the ray-casting source walks a bounding-volume tree over the mesh's own faces and tests
  each triangle (function mj_rayMesh, using mesh_vert and mesh_face). Rays therefore hit the true scanned
  surface, not the hull. A simulated lidar and the rangefinder sensor see concave rooms correctly even where
  collision geometry is simplified.
- Correction, dates: 4.0.0 is 2026-11-06 on the package index and 2026-11-07 on GitHub; 4.0.1 followed on
  2026-11-11.
- Added: since 4.0.0 the pip package "mujoco" is a bundle of mujoco-core and mujoco-studio, and there are two
  renderers (the classic OpenGL one and a newer one called Filament). 4.0.0 changed depth output ("Perspective
  depth now projects with the finite zfar plane"), so depth values may differ from 3.x. 4.1.0 added fisheye
  projection and lens distortion to cameras. The engine also has a signed-distance collision type that keeps
  concave shape, a possible alternative to convex decomposition that was not evaluated. obj2mjcf has had no
  commit since 2024-10-15. MuJoCo Menagerie (the official robot model collection) has eight quadrupeds and no
  Mini Pupper, Petoi or hexapod model.
- Not checked: the manual-work estimate; tick cost with a room-sized mesh; headless depth rendering in 4.1.
- Sources: https://github.com/google-deepmind/mujoco/releases.atom ; https://pypi.org/pypi/mujoco/json ;
  https://mujoco.readthedocs.io/en/stable/changelog.html ; https://mujoco.readthedocs.io/en/stable/programming/simulation.html ;
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/src/engine/engine_ray.c ;
  https://mujoco.readthedocs.io/en/stable/python.html ; https://raw.githubusercontent.com/kevinzakka/obj2mjcf/main/README.md ;
  https://github.com/google-deepmind/mujoco_menagerie

### E36 Genesis World with Nyx renderer

- Confirmed: pip install; Python 3.12 to 3.14; Apache 2.0 for Genesis World; URDF and MJCF import; sensor
  examples for depth camera, lidar, inertial and contact; a "Genesis World 1.0" post in May 2026; Nyx
  documents colour output only; a splat is loaded once at scene build and cannot be moved afterwards.
- Correction, version: the latest release is 1.5.1 (2026-12-11), with 1.5.0 on 2026-11-23.
- Correction, Nyx facts that the survey called unknown: Nyx installs as "pip install gs-nyx-plugin" (0.1.10),
  which pulls a compiled renderer wheel and Genesis World 1.4.x, so it does not pair with the newest 1.5
  release. It supports Python 3.10 to 3.13 on Linux ("validated on Ubuntu 22.04", needs glibc 2.34 or newer).
  It needs a graphics card and driver exposing the Vulkan ray-tracing extensions; a GeForce RTX card
  qualifies. There is "no CPU fallback". The headless instructions say to install Mesa libraries with sudo
  apt-get (libglu1-mesa, libegl-mesa0, libgl1-mesa-dev).
- Local facts: the Mesa EGL library and the NVIDIA ray-tracing libraries are present. The GLU library and the
  OpenGL development package are absent, so the headless step may hit the no-root rule.
- Still unknown: the Nyx licence (its GitHub repository is tagged Apache 2.0 but holds documentation, examples
  and wheels, not renderer source); video memory need; depth or lidar from a splat; determinism. The
  independent preprint cited under E15 found Genesis v0.3.11 repeatable both ways, for physics only.
- Sources: https://pypi.org/pypi/genesis-world/json ; https://github.com/Genesis-Embodied-AI/genesis-world/releases.atom ;
  https://raw.githubusercontent.com/Genesis-Embodied-AI/genesis-world/main/README.md ;
  https://genesis-embodied-ai.github.io/genesis-nyx/latest/user_guide/installation.html ;
  https://genesis-embodied-ai.github.io/genesis-nyx/latest/user_guide/advanced/splats.html ;
  https://genesis-world.readthedocs.io/en/latest/user_guide/rendering/nyx_renderer.html ;
  https://github.com/Genesis-Embodied-AI/genesis-nyx

### E39 Build-it-yourself floating sensor (Open3D mesh ray casting, optional gsplat)

- Confirmed: Open3D's ray-casting scene returns hit distance, geometry id, triangle id and normal, builds
  pinhole camera rays, and takes a thread-count argument; it runs on the processor (and optionally a SYCL
  graphics device). gsplat's reference lists a "lidar" camera model and depth modes. The CUDA 12.8 toolkit is
  installed here (nvcc 12.8.93).
- Correction, Open3D: version 0.20.0 is out (package index 2026-09-16, GitHub release 2026-09-29), with
  Linux wheels for Python 3.10 to 3.14 (needs glibc 2.35 or newer), MIT licence. The "release" documentation
  address still serves 0.19.0 pages.
- Correction, gsplat: the newest package-index release is 1.5.3 from 2025-07-04. The lidar camera model was
  added in March 2026 and is described as part of an unreleased 1.6.0, so it requires installing from the git
  repository. The last commit on the main branch is 2026-09-19; the survey's "push 2026-12-03" could not be
  confirmed. conda-forge carries prebuilt gsplat 1.5.3 for Python 3.10 to 3.15.
- Local fact: gsplat compiles its CUDA code on first use and needs the ninja build tool, which is not
  installed (pip-installable, no root).
- Not checked: whether the processor ray caster is byte-identical across runs and thread counts.
- Sources: https://pypi.org/pypi/open3d/json ; https://github.com/isl-org/Open3D/releases.atom ;
  https://www.open3d.org/docs/release/python_api/open3d.t.geometry.RaycastingScene.html ;
  https://pypi.org/pypi/gsplat/json ; https://raw.githubusercontent.com/nerfstudio-project/gsplat/main/README.md ;
  https://docs.gsplat.studio/main/apis/rasterization.html ; https://github.com/nerfstudio-project/gsplat/commits.atom

### E42 RTAB-Map (phone app and mapping library)

- Confirmed: release 0.24.2 on 2026-10-25; commits on 2026-12-14; BSD 3-Clause; the phone app is free, is at
  0.24.2, says "3D reconstruction available only with LiDAR sensor", exports PLY, LAS, LAZ and OBJ plus its
  own database format, and carries the label "Data Not Collected".
- Correction: a rootless Linux route exists. RoboStack publishes the library as ros-humble-rtabmap and
  ros-jazzy-rtabmap, version 0.23.14, for 64-bit Linux (uploads 2026-12-06 and 2026-11-20). There is no
  conda-forge package named rtabmap and the release notes mention no AppImage, so RoboStack through pixi or
  micromamba is the route. Untested here.
- Not checked: that the database holds the raw colour, depth and pose stream; the robot scanning its own home.
- Sources: https://github.com/introlab/rtabmap/releases.atom ; https://github.com/introlab/rtabmap/releases/tag/0.24.2 ;
  https://apps.apple.com/us/app/rtab-map-3d-lidar-scanner/id1564774365 ;
  https://raw.githubusercontent.com/introlab/rtabmap/master/LICENSE ;
  https://api.anaconda.org/package/robostack-humble/ros-humble-rtabmap

### E45 DISCOVERSE

- Confirmed: MIT; IROS 2025; MuJoCo scenes with splat rendering; colour, depth, point cloud and an optional
  lidar module; arms, hands and a few wheeled bases, no legged robot; the README's newest dated note is
  2025-02-19.
- Added: commits continued after that note, the last being 2026-02-24; nothing in the ten months since. The
  README's install uses Conda with Python 3.10 and "pip install -e ."; a plain virtual environment is likely
  to work but was not tried.
- Added, on the survey's remark that MuJoCo Warp supersedes it: MuJoCo Warp's README does list Gaussian splat
  rendering as a capability. The preprint cited under E15 found MuJoCo Warp not repeatable run to run.
- Sources: https://raw.githubusercontent.com/TATP-233/DISCOVERSE/main/README.md ;
  https://github.com/TATP-233/DISCOVERSE/commits.atom ; https://raw.githubusercontent.com/google-deepmind/mujoco_warp/main/README.md

### E48 RoboGSim

- Confirmed: no code. The project page's "Github" link points back to the project page itself; a search found
  no repository. Built in Isaac Sim, arm only, paper revised August 2025.
- Sources: https://robogsim.github.io ; https://arxiv.org/abs/2411.11839

### E51 Other 2026 splat simulators (NavGSim, ReaDy-Go, GS-Playground, Image2Sim)

- Confirmed: NavGSim has one commit (2026-03-07), 27 stars, Apache 2.0, Conda with Python 3.12, colour only,
  action interface left to the user. ReaDy-Go has three commits, MIT, "tested on Ubuntu 20.04" with CUDA 11.8,
  colour only, animated human avatars. Image2Sim's paper page links no code.
- Correction: GS-Playground has a public repository, https://github.com/discoverse-dev/gs_playground (MIT, 25
  commits, 520 stars). It describes itself as a preview: "The paper system is larger than this preview
  repository". It installs with uv, targets 64-bit Linux with an NVIDIA card, renders colour and depth from
  batched splats, and ships Unitree Go2 and G1 configurations. Lidar modules, the full simulator interface and
  the benchmark are listed as coming. Uses a CUDA 12.8 PyTorch wheel, which matches this machine.
- Correction: ReaDy-Go's last commit is 2026-09-04.
- Not checked: the date of the GS-Playground preview's last commit.
- Sources: https://github.com/2003jiahang/NavGSim ; https://github.com/syeon-yoo/ready-go ;
  https://gsplayground.github.io/ ; https://github.com/discoverse-dev/gs_playground ; https://arxiv.org/abs/2607.05765

### E54 ScanNet++

- Confirmed: 1,006 scenes; default download about 1.5 TB (over the 902 GB free here); meshes and semantics
  132 GB; phone video at 60 frames per second with 256x192 lidar depth, poses and inertial data; latest
  update 2025-10-30; non-commercial research and education only.
- Correction, access: the terms require the requester's and a supervisor's signatures, "Signatures must be
  handwritten. Digital signatures cannot be accepted." A person without a supervisor may apply only if they
  are among "established researchers with a publicly verifiable research profile (postdocs, junior professors,
  senior researchers in companies)". Data may be passed to colleagues only after they also sign.
- Sources: https://scannetpp.mlsg.cit.tum.de/scannetpp/documentation ; https://scannetpp.mlsg.cit.tum.de/scannetpp/changelog ;
  https://scannetpp.mlsg.cit.tum.de/scannetpp/static/scannetpp-terms-of-use.pdf

### E57 InteriorGS

- Confirmed: 1,000 scenes in version 2.0 (2025-08-01); not real places: the card says the team rendered
  "handcrafted 3D environments" and reconstructed splats from the renders; gated on Hugging Face under its own
  terms of use; occupancy maps and object boxes included; 43.8 GB.
- Not checked: the terms text.
- Sources: https://huggingface.co/datasets/spatialverse/InteriorGS

### E60 SCAND (Socially Compliant Navigation Dataset)

- Confirmed: 138 trajectories, 8.7 hours, 25 miles; a Clearpath Jackal and a Boston Dynamics Spot; Velodyne
  16-beam lidar at 10 Hz, front colour camera (Azure Kinect) at 20 Hz, inertial unit at 16 Hz; the Jackal adds
  a stereo camera at 20 Hz and wheel odometry at 30 Hz; Spot adds five body cameras at 5 Hz, visual odometry
  and leg joint angles; joystick commands recorded, rate not stated; ROS bag format. The pure-Python reader
  "rosbags" is current (0.11.11, 2026-11-27, Python 3.10 or newer).
- Not checked: the licence and the total size. The Texas Data Repository page and its programming interface
  both refused automated access today (HTTP 403). The paper does not say whether the Kinect's depth stream was
  recorded. The project page still calls the citation a "DRAFT VERSION".
- Sources: https://www.cs.utexas.edu/~xiao/SCAND/SCAND.html ; https://ar5iv.labs.arxiv.org/html/2203.15041 ;
  https://pypi.org/pypi/rosbags/json

### E63 Combined navigation collections (GNM, ViNT, NoMaD training data)

- Confirmed: MIT code; sources RECON, TartanDrive, SCAND, a modified GoStanford set and SACSoN/HuRoN; the
  processed form is forward-camera JPEG frames plus position and heading per frame; nothing else is kept;
  some data used in the papers is unreleased.
- Correction: the repository does have one release, "ViNT v1 Release" (2023-10-06). The last commit is
  2024-09-15, so the code is dormant.
- Sources: https://github.com/robodhruv/visualnav-transformer ; https://github.com/robodhruv/visualnav-transformer/releases.atom ;
  https://github.com/robodhruv/visualnav-transformer/commits.atom

### E66 CODa (UT Campus Object Dataset)

- Confirmed: 8.5 hours; 1.3 million 3-D boxes with instance identities; 53 classes; 58 annotated minutes;
  128-channel lidar and stereo colour at 10 frames per second, a colour-and-depth sensor at 7, inertial unit
  at 40 Hz; robot poses provided; CC BY-NC-SA 4.0.
- Added: version 2, with globally consistent poses, is dated December 2023; the first release was September
  2023. No joystick or command stream is mentioned on the page or in the abstract.
- Not checked: dataset size; which of the 53 classes move.
- Sources: https://amrl.cs.utexas.edu/coda/ ; https://arxiv.org/abs/2309.13549

### E69 OpenLORIS-Scene

- Confirmed: 22 sequences, 2,244 seconds, in an office, corridor, home, cafe and market; colour and depth at
  848x480 and 30 frames per second; fisheye tracker; two inertial units; wheel odometry at 20 Hz; laser scan
  at 40 Hz; cameras about 1 m high; no commands.
- Correction, access: since December 2025 the old file-sharing links are dead. The data is on Hugging Face
  (shixuesong/openloris-scene, not gated) and on Baidu Pan. The current download page mentions no form.
- Correction, licence: Creative Commons Attribution-NoDerivatives 4.0. The page says any use is allowed,
  including commercial, except distributing derivative datasets.
- Correction, size: ROS bags are about 88 GB compressed and 284 GB unpacked; the image-file packages are
  about 105 GB; the Hugging Face repository totals 208 GB because it holds both forms.
- Correction, lidar: 270 degrees everywhere except the market, which has a 360-degree unit with 30 degrees of
  vertical view. The image-file packages leave the laser scans out; only the bags have them. So "exactly the
  robot's sensor set" holds for the bags, with a 270-degree rather than 360-degree lidar.
- Sources: https://lifelong-robotic-vision.github.io/dataset/scene ;
  https://raw.githubusercontent.com/lifelong-robotic-vision/OpenLORIS-Scene/master/download.md ;
  https://huggingface.co/datasets/shixuesong/openloris-scene

### E72 TUM RGB-D

- Confirmed: CC BY 4.0; colour and depth 640x480 at 30 Hz; accelerometer data; motion-capture ground truth at
  100 Hz; nine sequences with a sitting or walking person, 23.63 to 142.08 seconds; four robot-carried
  sequences; archives or ROS bags.
- Not checked: whether robot odometry is in the files.
- Sources: https://cvg.cit.tum.de/data/datasets/rgbd-dataset ; https://cvg.cit.tum.de/data/datasets/rgbd-dataset/download

### E75 Announced but not available (LynxScenes, R-KNav, CoEgoGuide)

- Confirmed: LynxScenes (arXiv 2610.18093, October 2026) is 833.6 hours from a wheel-legged robot with four
  fisheye cameras, two lidars, inertial unit and odometry; "planned for public release", no address given.
  R-KNav is 10,000 hours from sidewalk delivery robots; the public sample is about 30 minutes (1.24 GB, four
  cameras, speed commands logged, lidar excluded); the full set is by request under its own licence.
  CoEgoGuide (arXiv 2612.19403, 2026-12-11) is 9.79 hours over 178 trajectories from a quadruped guide robot;
  no download is mentioned.
- Added: the R-KNav sample page also mentions a 300-hour sample granted through a separate page.
- Sources: https://arxiv.org/abs/2610.18093 ; https://huggingface.co/datasets/robotcom/R-KNav_sample ;
  https://arxiv.org/abs/2612.19403

### E78 Aria Everyday Activities

- Confirmed: 143 recordings, 5 locations, over 7.5 hours, 53 with two wearers; the sensor list as stated;
  per-frame trajectory and eye gaze; an email address is required; non-commercial research only, no
  redistribution, and no identifying of people. The reader library is current (2.4.1, 2026-12-03, wheels for
  Python 3.10 to 3.14).
- Not checked: total size.
- Sources: https://www.projectaria.com/datasets/aea/ ; https://www.projectaria.com/datasets/aea/license/ ;
  https://huggingface.co/datasets/projectaria/aria-everyday-activities ; https://pypi.org/pypi/projectaria-tools/json

### E81 Ego4D

- Confirmed: about 3,600 hours, 926 camera wearers, 74 locations, 9 countries; access through Lab22; an
  individual may sign; about 48 hours for approval; credentials expire after 14 days; about 7.1 TB primary
  and over 30 TB in full; a pip download tool (ego4d 1.7.3, 2024-06-08).
- Not checked: the licence terms text; per-modality hour counts.
- Sources: https://ego4d-data.org/docs/ ; https://ego4d-data.org/docs/start-here/ ; https://pypi.org/pypi/ego4d/json

### E84 HD-EPIC

- Confirmed: 41 hours, 9 home kitchens, about 20 thousand labelled object movements, a 3-D model of each
  kitchen, CVPR 2025.
- Correction, licence and access: the University of Bristol data repository lists the dataset under Creative
  Commons Attribution 4.0, published 2025-03-14, DOI 10.5523/bris.3cqb5b81wk2dc2379fx1mrxh47, with a direct
  download of 2.3 TiB and per-part downloads. No application is described.
- Correction, contents: raw glasses recordings are released. Parts and sizes from the project page: raw
  files 1.9 TB, videos 115.5 GB, position-and-gaze data 349 GB, audio 27 GB, kitchen models 1.35 GB, hand
  masks 1.95 GB. Per-frame device pose and gaze are available. The full set exceeds the 902 GB free here; the
  videos with pose and gaze (about 465 GB) fit.
- Sources: https://data.bris.ac.uk/data/dataset/3cqb5b81wk2dc2379fx1mrxh47 ; https://hd-epic.github.io/ ;
  https://raw.githubusercontent.com/hd-epic/hd-epic-annotations/main/README.md ; https://arxiv.org/abs/2502.04144

### E87 BabyView

- Confirmed: latest public release 2,701 hours from 50 children (released October 2026); 4,219 hours from 99
  children collected; 31 hours of preschool data; inertial data at about 200 Hz published separately; page
  updated 2026-12-09; collection continuing through 2026-2027. Access is through Databrary, whose guide
  answers "No" to whether a person not associated with an institution can be authorised, and requires the
  institution to maintain an ethics board. The access page's rule for AI tools reads: "only let it open
  BabyView videos, frames, audio, or transcripts if the model runs locally or under terms that bar the
  provider from training on or otherwise reusing your inputs".
- Added: the inertial files are hosted on a different service (Redivis), not Databrary.
- Not checked: the access terms of the inertial files.
- Sources: https://babyview-project.github.io/dataset ; https://babyview-project.github.io/access ;
  https://databrary.github.io/guide/more-information/faq.html

### E90 Xperience-10M

- Confirmed: 10,000 hours; four fisheye and two stereo cameras, stereo depth, pose, hand and body motion
  capture, inertial data, audio; non-commercial; "Access is reviewed manually"; a signed agreement may be
  required.
- Correction: the description says about 1 PB but the repository's file listing shows 31.9 TB, and the page
  does not explain the gap. Either figure is far beyond the disk here.
- Added: a separate sample repository (a coffee-making example) is linked.
- Not checked: the sample's size and whether it is gated.
- Sources: https://huggingface.co/datasets/ropedia-ai/xperience-10m

### E93 MangDang Mini Pupper 2 and Mini Pupper 2 Pro

- Confirmed: all three Mini Pupper 2 kits are unavailable in the vendor store today (pre-assembled at 649);
  no Pro model is listed; the lidar module (STL-06P) is 119 and available; the camera module is colour only;
  450 g; 12 servos with position feedback (Pro: plus velocity and torque); 1,000 mAh battery with no stated
  run time; stock gait step 0.015 s, top speed 0.20 m/s and 2 rad/s; Humble branch last commit 2026-05-30;
  Jazzy branch (named ros2-jazzy) last updated 2026-10-23; the vendor's "Bye Humble, you will be missed" post
  is dated 2026-06-08; software Apache 2.0; not in MuJoCo Menagerie.
- Correction, depth camera: the 2022 launch article lists "Support for the OpenCV AI Kit Lite camera", which
  is a stereo depth camera. So a depth camera was an advertised option at launch even though no kit in the
  store includes one today. Whether the current software still supports it was not checked.
- Correction, successor: Mini Pupper 4 is not a shipping product. The store lists a "Pioneer Program" entry
  (published 2026-10-27, priced 299, unavailable) and a "Secret Reward Pre-order" entry priced 5 (2026-11-27).
- Added: the Jazzy branch's README mentions no simulator; the Gazebo Harmonic remark is from the forum post.
- Sources: https://mangdang.store/products.json?limit=50 ; https://github.com/mangdangroboticsclub/mini_pupper_ros/branches/all ;
  https://discourse.openrobotics.org/t/new-ros-2-features-for-mini-pupper-2/50806 ;
  https://www.cnx-software.com/2022/10/19/mini-pupper-2-raspberry-pi-4-cm4-robot-dog-esp32-ros2-servo-feedback/ ;
  https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-dev/stanford_controller/stanford_controller/Config.py ;
  https://raw.githubusercontent.com/mangdangroboticsclub/mini_pupper_ros/ros2-jazzy/README.md

### E96 Petoi Bittle X V2

- Confirmed: 269 to 353 g; 9 servo joints; ESP32 controller; inertial sensor MPU6050 or ICM42670; battery
  7.4 V 1000 mAh, about 1 hour; Python interface over serial, plus Bluetooth and WiFi; camera module 28.99;
  feedback servos sold separately (10-pack 107.99); no lidar or depth sensor; store updated 2026-12-14.
- Not checked: the robot's own price variants (the store feed was cut off before them); the community robot
  description file.
- Sources: https://petoi.com/pages/robot-dog-bittle-x-technical-specifications ; https://www.petoi.com/products.json?limit=30

### E99 Hiwonder MechDog

- Confirmed: about 560 g; 8 servos; ESP32; inertial sensor, ultrasonic distance sensor, 320x240 camera;
  battery up to 60 minutes; Python, Scratch and Arduino; no ROS, robot description file, lidar or depth
  mentioned; 299.99 to 569.99; store entry updated 2026-12-15.
- Not checked: stock status.
- Sources: https://www.hiwonder.com/products/mechdog.json

## Facts read from the workstation today

These decide several "runs here" judgements above.

| item | found |
|------|-------|
| Operating system and C library | Ubuntu 24.04.5, glibc 2.39, kernel 5.15 |
| Graphics card and driver | GeForce RTX 4070 SUPER, 12,282 MiB, driver 580.178.04 |
| Python interpreters | 3.10.20, 3.11.15, 3.12.3, 3.13.15, each with its C headers; no Python 2 |
| Package tools | uv present; pixi, conda, mamba, micromamba, docker, podman, apptainer absent |
| Vulkan | loader library present; NVIDIA driver file at /etc/vulkan/icd.d/nvidia_icd.json; NVIDIA layer file present; the vulkaninfo tool is absent |
| EGL | NVIDIA and Mesa vendor files present; NVIDIA EGL library present |
| Ray-tracing libraries | NVIDIA ray-tracing core and OptiX libraries present |
| Development headers | OpenGL, EGL, X11, Vulkan, jsoncpp, glm and epoxy headers all absent |
| CUDA toolkit | 12.8 (nvcc 12.8.93) |
| Build tools | gcc and g++ 13.3, make 4.3, git 2.43 present; ninja absent; the cmake command in the user folder is broken (its Python module is missing) |
| Robot middleware | no ROS, no Gazebo |
| Free disk | 902 GB on the home disk |
| X display | none set; Xvfb is installed |

## Limits of this check

- No simulator was installed or run, so every "runs here" entry is a reading of requirements, not a result.
- Most web pages were read through an automated page reader that returns extracts, so short quotations are as
  that reader returned them and may differ from the page by a word. These were read as raw text instead and
  can be trusted to the letter: the Mini Pupper robot description, world, installer and gait files; the
  MuJoCo ray-casting source; the Habitat-GS licence; the ScanNet++ and Matterport3D terms; and all package
  index, conda index and release-feed data.
- GitHub's programming interface rate-limited anonymous requests today, so repository facts come from the
  public commit and release feeds and from repository pages; star counts and "archived" flags were read only
  where a page showed them.
- The Texas Data Repository refused automated access, which leaves the SCAND licence and size open.
- Dates of commits are from the main branch feed of each repository; work on other branches is not counted.
