# Fact-check of the surveyed environments: second batch (34 candidates)

Checked on 2026-12-15.

## What this file is

The five survey files in this directory (10-real-scan-indoor-simulators.md to 50-physical-robots.md) list
candidate environments for egocentric perception experiments: simulators, scene datasets, reconstruction
pipelines, recorded datasets and physical robots. This file re-checks the claims made about 34 of those
candidates against primary sources: the project's own repository, release feed, package index entry,
documentation and dataset card.

How the checking was done, so the reader knows what each statement rests on:

- Repository state (archived or not, last commit, releases) was read from the public GitHub page and its
  release and commit feeds.
- Package facts (latest version, upload date, supported Python versions, which prebuilt files exist) were read
  from the PyPI, Hugging Face and Anaconda index files.
- Documentation pages were read through a page-summarising tool. Long pages were sometimes cut off; where that
  hid the relevant part, the item is listed under "could not check".
- Nothing was installed, built or run, and no dataset was downloaded. Every statement about whether something
  runs on the workstation is a judgement from stated requirements plus what is already on the machine. It is
  never the result of a trial.

Words used for the overall verdict:

- "holds": no claim that was checked turned out wrong.
- "holds with corrections": at least one claim was wrong or out of date; the corrected fact is given. The
  survey's general picture of the candidate still stands unless the notes say otherwise.

The id in the first column is the candidate number assigned by the survey; the survey files themselves use the
names, so search for the name.

## Corrections most likely to change a decision

These are ordered by how much they matter for choosing an environment.

1. Habitat-Sim (Meta's indoor simulator that loads scanned buildings) has fewer ready-made packages than the
   survey implies. The stable package channel holds version 0.3.3 only, built for Python 3.9 only, and nothing
   for the final version 0.3.4. A second "nightly" channel holds builds made on the day the repository was
   archived (2026-10-26) for Python 3.10 and 3.11, including the headless variant with physics. There is no
   Python 3.12 build anywhere. The pip package named habitat-sim-uv-wheels-experimental is an unofficial build
   of the much older version 0.2.2 for Python 3.13 and is not a route to the current code.
2. Habitat-Sim can render a 360-degree depth panorama (an "equirectangular" depth sensor exists in its source
   and tests). The survey said no lidar was found and that a 2-D lidar scan would have to be derived from depth
   in some unverified way; the panorama gives a concrete way to do it (read one horizontal row).
3. MuJoCo Warp (MuJoCo on the graphics card) does document reproducibility: runs on the processor are
   deterministic by default, and a switch gives bit-identical repeats on the same graphics card. The survey said
   no statement was found. MuJoCo Warp also has numbered releases (4.1.0 on 2026-12-01), which the survey said
   it lacked.
4. A ready-trained walking controller for a small quadruped does exist for MuJoCo. The MuJoCo Playground
   repository still contains a trained Unitree Go1 velocity-following policy as a file (go1_policy.onnx) with a
   script that runs it in ordinary processor MuJoCo. The survey said no gait could be downloaded. The mjlab
   framework also ships a Go1 walking task, which the survey had not confirmed.
5. Genesis World (Python physics simulator) documents reproducibility too: a seed, plus a deterministic mode
   that is on by default and "reproduces the previous run bit-for-bit on a given machine", with the warning that
   graphics-card back ends support this only partially and the processor back end should be used where it must
   hold. The survey said this was undocumented.
6. The Replica scans are not a small download. The download script fetches 17 parts totalling 33.9 GB, and it
   calls a decompression tool (unpigz) that is not installed on this workstation.
7. One HM3D building can be fetched without any account: the dataset's public repository serves an example
   scene (162 MB) directly. Everything else still needs the Matterport account, access request and API token.
8. ThreeDWorld is not strictly blocked. Its documentation says an X display server must be started with sudo,
   but this workstation already has the Xvfb virtual display installed, which any user can start. That would
   give software rendering only, and nobody has shown ThreeDWorld working that way, so it remains a poor
   choice; the survey's reason for rejecting it is just weaker than stated.
9. The O3DE game engine released version 26.10 on 2026-11-20. The survey listed 26.10 as still in development.
   The engine's robotics add-on still needs ROS 2 installed from system packages, so the verdict (cannot run
   here) is unchanged.
10. GrandTour (legged robot recordings): the paper gives mission length as 3 to 7 minutes, not 3 to 16; the
    Hugging Face index reports 2.68 TB stored, not 2.11 TB. The licence conflict the survey reported is real.
11. EgoWalk (chest-camera walking recordings) does state a licence: MIT, on all three of its Hugging Face
    datasets. The survey said the licence was unconfirmed.
12. Visual Experience Dataset: the paper says the videos are visible to "researchers who have a Databrary
    account". The survey left open whether videos download without authorisation; the answer is that an account
    is needed. Gaze and head-tracking files are on the Open Science Framework without that restriction.
13. Unitree Go2 software: the official Python kit needs the cyclonedds package at exactly version 0.10.2, and
    prebuilt files for that version exist for Python 3.7 to 3.10. So on Python 3.10 no source build is needed; on
    Python 3.11 or 3.12 it is.
14. VR-Robo (quadruped in reconstructed rooms) pins NVIDIA Isaac Sim 4.2 and Isaac Lab 1.3 from 2024, not the
    current Isaac Sim 6. The survey's reason for "unlikely to run" (16 GB of video memory, newer driver) quotes
    the requirements of the wrong version. The stronger obstacle is an old pinned stack in two Conda
    environments; whether it runs here is unknown.

## Table: one row per candidate

| id | name | overall | what was checked | what was wrong or out of date | could not check |
|---|---|---|---|---|---|
| E2 | HM3D and HM3D-Semantics | holds with corrections | File sizes, version, object counts, access steps, repository state | One example scene (162 MB) downloads from the public repository with no account | Which personal details the access form asks for; how long approval takes |
| E5 | Replica | holds with corrections | Licence text, download script, release and last commit dates, download size | Download is 33.9 GB in 17 parts, not small; script needs unpigz, absent here | Whether the scans look good at floor height |
| E8 | Habitat 3.0 | holds | Speed figures, robot sensors, robot actions, how people move, scene set | Only the simulator repository is archived; the companion Habitat-Lab repository is not | Whether the robot's legs are physically simulated; reproducibility |
| E11 | OmniGibson with BEHAVIOR-1K | holds | Release and commit dates, requirements from both the project and NVIDIA, install script, lidar defaults, robot list | NVIDIA's driver number is "tested with", not a stated minimum | Whether it runs in 12 GB; tick cost; reproducibility |
| E14 | ThreeDWorld | holds with corrections | Last release and commit, licence, install and server documentation | "Blocked" is too strong: Xvfb is installed here and needs no root (software rendering only, untested) | Whether the Unity program starts under Xvfb |
| E17 | InternUtopia | holds | Requirements, release and commit dates, licence, asset gate | Nothing wrong; repository now lives under a renamed organisation | Sensors, moving people, whether it runs on Ubuntu 24.04 |
| E20 | MuJoCo Warp and mjlab | holds with corrections | Releases, package metadata, determinism documentation, quadruped tasks, pretrained gaits, sensor patterns, install requirements | Four claims wrong: no versions (has 4.1.0); no determinism statement (has one); Go1 task unconfirmed (exists); no gait download (one exists) | Video memory for training; tick cost for one world; a 360-degree lidar ray pattern |
| E23 | Genesis World | holds with corrections | Release dates and count, package metadata, install documentation, determinism documentation, ray sensors, examples | Reproducibility is documented, not undocumented | Video memory need; tick cost; a trial run |
| E26 | CoppeliaSim | holds | Version, download targets, licence wording, stepping interface | Nothing wrong | Release date; prices; in-process use; reproducibility |
| E29 | O3DE | holds with corrections | Releases, licence, robotics add-on requirements | 26.10 was released 2026-11-20, not "in development" | Hardware requirements; any way to step it from Python |
| E32 | Habitat-Sim with scanned meshes | holds with corrections | Archive date, release feed, both package channels, pip package, build prerequisites, sensors, speed claims | Prebuilt packages are narrower than implied (see correction 1); a 360-degree depth sensor exists | Whether a prebuilt package runs on Ubuntu 24.04 without root; render reproducibility |
| E35 | Habitat-GS | holds with corrections | Licence text, install steps, last commit, paper figures, shipped scene set | Shipped set is now 129 scenes (65 the authors reconstructed, 64 from the synthetic InteriorGS set), not 4 synthetic to 1 real | Which of the 65 are real captures; whether the source build works here |
| E38 | GaussGym | holds with corrections | Setup script, licence file, last commit, to-do list, dataset gating | Scene datasets are not gated on Hugging Face (the project's own instructions say login is required) | Whether Isaac Gym Preview 4 runs on Ubuntu 24.04; video memory |
| E41 | Scaniverse | holds | Platforms and export formats on the vendor page | Nothing wrong | Free of charge; on-device processing; lidar optional |
| E44 | VR-Robo | holds with corrections | Readme, install instructions, last commit, licence | Last commit is 2025-06-20; it pins Isaac Sim 4.2, so the quoted 16 GB and driver figures are for the wrong version | Requirements of Isaac Sim 4.2 (page gone); whether it runs here |
| E47 | LucidSim | holds | Last commit, licence, readme | Nothing wrong | Nothing further attempted |
| E50 | NeRF2Real | holds | Search for a code release | Nothing wrong | Absence of code cannot be proven |
| E53 | Replica and ReplicaCAD | holds with corrections | As E5, plus the ReplicaCAD page | Replica is 33.9 GB; ReplicaCAD has 105 arrangements of which 84 are published | Nothing further |
| E56 | Aria Digital Twin | holds | Sequence counts on both Meta pages, object counts, tool release, access steps | Nothing wrong; the 200 versus 236 disagreement is real | Camera frame rates; whether room models download |
| E59 | GrandTour | holds with corrections | Licence statements, gating, stored size, mission facts from the paper, sensors, commands | Missions are 3 to 7 minutes in the paper (not 3 to 16); index reports 2.68 TB (not 2.11 TB) | Rates of the command and joint streams; size per mission |
| E62 | RECON | holds with corrections | Archive size, licence, the converted copy's contents | The converted copy stores actions as positions, not velocity commands | Whether the original files store velocity commands; file format |
| E65 | TartanDrive 2.0 | holds | Paper summary, repository state, licence, converted copy | Last commit is 2026-02-10 (survey said date not shown) | Action definition in the original recordings beyond the channel name |
| E68 | EgoWalk | holds with corrections | Dataset cards, licence tags, gating, paper versions | Licence is MIT; main dataset updated 2026-04-17; paper revised 2026-04-19 | Camera mounting and frame rates |
| E71 | MIT Stata Center dataset | holds | Size, duration, licence, inactive notice | Nothing wrong | Whether the download links still work |
| E74 | Small quadruped recordings | holds | The Unitree Go2 set only | Nothing wrong in that set | The other three sets; all licences |
| E77 | Nymeria | holds with corrections | Dataset page, readme, licence, access step | Readme says 1,100 sequences per dataset; the dataset page says 1,200 | Size per sequence |
| E80 | Aria Gen 2 Pilot Dataset | holds | Sequence count, sensors, licence, tool requirements, package files | Nothing wrong; Ubuntu 24.04 is unlisted but the reader's package files are generic Linux builds | Total duration and size |
| E83 | EPIC-KITCHENS-100 | holds | Statistics, sizes, licence, 2026 activity | Nothing wrong | Video count and mean length |
| E86 | Visual Experience Dataset | holds with corrections | Paper: counts, hardware, licence, hosting | Videos need a Databrary account (survey left this open) | What a Databrary account requires; the volume page itself |
| E89 | Egocentric-10K | holds | Dataset card, licence, gating, size | Nothing wrong | Nothing further |
| E92 | Hiwonder ROSpider | holds | Store dates and prices, kit contents, lidar and camera naming, motion call, inertial sensor topic, documentation contradictions | Nothing wrong | Standard velocity topic; servo read-back; Gazebo lesson detail; where the robot model file is hosted |
| E95 | Unitree Go2 | holds with corrections | Variants, prices, lidar, software kit requirements, firmware lock, repository states | A source build of cyclonedds is not needed on Python 3.10; the C++ kit does have tagged releases | EDU price; official data rates; simulator determinism |
| E98 | Hiwonder PuppyPi | holds | Store prices, specifications, simulation lesson | Nothing confirmed wrong | Lidar model; which kits lack lidar; servo feedback |
| E101 | TurtleBot3 Burger and Waffle Pi | holds | Specifications, simulation package releases, repository states | Nothing wrong | Prices; simulators other than Gazebo |

## Whether each candidate runs on this workstation without root

The verdicts are "yes", "yes with effort", "no" or "unknown", each with the fact that decides it. None was
tried.

| id | name | verdict | deciding fact |
|---|---|---|---|
| E2 | HM3D | yes (data only) | 130 GB at most against 902 GB free; only useful through Habitat-Sim; needs an approved Matterport account |
| E5 | Replica | yes (data only) | 33.9 GB download; replace unpigz with gzip in the script |
| E8 | Habitat 3.0 | yes with effort | Same as Habitat-Sim, plus the Habitat-Lab layer |
| E11 | OmniGibson | unknown | Installs by pip without root (Python 3.12 and a suitable Linux are present), but 12 GB is under NVIDIA's listed 16 GB and the driver (580) is older than the one NVIDIA tested (595) |
| E14 | ThreeDWorld | no for graphics-card rendering; unknown for software rendering | Needs a display server; the real one needs root, the virtual one (Xvfb) is installed but unproven |
| E17 | InternUtopia | unknown | Ubuntu 24.04 not listed; built on Isaac Sim 4.5; assets behind a signed agreement |
| E20 | MuJoCo Warp and mjlab | yes | pip or uv packages; Python 3.11 and 3.12 present; needs driver 580 or newer and 580.178.04 is installed |
| E23 | Genesis World | yes | pip package for Python 3.12; the NVIDIA graphics libraries its guide installs with apt are already present |
| E26 | CoppeliaSim | unknown | An Ubuntu 24.04 build is offered; the licence, not the machine, is the obstacle |
| E29 | O3DE | no | Robotics add-on requires ROS 2 packages installed with apt |
| E32 | Habitat-Sim | yes with effort | Needs a user-space Conda-style tool and the nightly build for Python 3.10 or 3.11; a source build lacks headers here |
| E35 | Habitat-GS | unknown | Source build inside a Conda environment; headers would have to come from Conda |
| E38 | GaussGym | unknown | Depends on Isaac Gym Preview 4, which NVIDIA calls legacy and unsupported |
| E41 | Scaniverse | not applicable | Runs on a phone; its exported files are ordinary mesh and splat files |
| E44 | VR-Robo | unknown | Pinned 2024 Isaac stack in two Conda environments |
| E47 | LucidSim | unknown | Not examined further; rejected on other grounds |
| E50 | NeRF2Real | no | No code exists to run |
| E53 | Replica and ReplicaCAD | yes with effort | Through Habitat-Sim |
| E56 | Aria Digital Twin | yes | Reader is a pip package with generic Linux builds for Python 3.10 to 3.13 |
| E59 | GrandTour | yes, one mission at a time | Whole set (2.68 TB by the index) exceeds the 902 GB free; plain pip readers |
| E62 | RECON | yes | One 50 GB archive |
| E65 | TartanDrive 2.0 | yes | 13.3 GB converted copy |
| E68 | EgoWalk | yes | Plain files on Hugging Face |
| E71 | MIT Stata Center | yes in part | 2.3 TB exceeds 902 GB free; download not confirmed to work |
| E74 | Small quadruped recordings | yes with effort | ROS 1 recording files (the sample is 12.1 GB); reading them without ROS needs a third-party Python reader, which was not checked |
| E77 | Nymeria | yes, a few sequences | About 80 TB in full |
| E80 | Aria Gen 2 Pilot | yes | Same reader package as Aria Digital Twin |
| E83 | EPIC-KITCHENS-100 | yes in part | 740 GB plus 1.1 TB compressed; partial download possible |
| E86 | Visual Experience Dataset | yes | Plain video and tracking files; video access needs an account |
| E89 | Egocentric-10K | yes in part | 16.4 TB in full |
| E92 | Hiwonder ROSpider | yes for recordings; live control needs a bridge | Recordings read with pip packages (mcap 1.7.0, mcap-ros2-support 0.7.0, both pure Python); no ROS can be installed here |
| E95 | Unitree Go2 | yes for the simulator model and the software kit | MuJoCo runs on the processor; cyclonedds 0.10.2 has a prebuilt file for Python 3.10 |
| E98 | Hiwonder PuppyPi | yes for recordings; live control needs a bridge | Same as the ROSpider |
| E101 | TurtleBot3 | no for its simulator | Gazebo and ROS 2 packages install with apt |

## Notes per candidate

Each note gives the corrected or confirmed facts with the page they were read from.

### E2 HM3D and HM3D-Semantics

- Confirmed: 1,000 scans; version 0.2; training set in simulator format 27 GB, validation 3.3 GB, 10-scene mini
  set 390 MB; 130 GB for the whole listing. Semantics: 216 buildings, 142,646 object instances.
  https://github.com/matterport/habitat-matterport-3dresearch and https://aihabitat.org/datasets/hm3d-semantics/
- Confirmed: access needs a free Matterport account, then "Request Access" under Developer Tools; use is
  "for academic, non-commercial purposes only". The download tool takes an API token id and secret.
  https://matterport.com/habitat-matterport-3d-research-dataset and
  https://github.com/facebookresearch/habitat-sim/blob/main/DATASETS.md
- Correction: the repository itself serves an example scene, file example/hm3d-example-habitat-v0.2.tar,
  161,792,000 bytes: a header request for it succeeded and reported that size with no login. The file itself
  was not downloaded. The same academic terms apply.
- The repository's last commit is 2023-03-25; it is public and not archived.
- Not checked: the fields of the access form; approval time.

### E5 Replica, and E53 Replica and ReplicaCAD

- Confirmed: 18 scenes; licence is the "Replica Dataset Research Terms" (research or education that is
  non-commercial or not-for-profit; the licence's own question-and-answer section says staff of commercial
  research organisations may use it for research). No application step; the script needs no credentials.
  https://github.com/facebookresearch/Replica-Dataset
- Confirmed: release "Replica Dataset v1" dated 2019-06-14; last commit 2024-07-22.
- Correction: the download is not small. The script fetches 17 parts; the sizes reported by the server sum to
  33,859,047,808 bytes (33.9 GB) before unpacking. The script pipes them through unpigz, which is not installed on this workstation
  (wget and unzip are). gzip can do the same job if the script is edited.
- ReplicaCAD, confirmed: licence CC BY 4.0; "an artist recreation of the scanned FRL apartment"; 105
  arrangements exist (5 large variations, each with small variations), of which 84 are in the download and 21
  are withheld as a test set; plus 6 staged recreations and 1 empty scene; "6+ URDF assets defining articulated
  furniture and door properties". https://aihabitat.org/datasets/replica_cad/
- The Habitat-Sim readme also offers "105 scene variations with pre-baked lighting" (480 MB). The two numbers
  (84 and 105) refer to different downloads.

### E8 Habitat 3.0

- Confirmed from the paper: one robot in one environment runs at 245 frames per second, a robot with a person at
  136; 16 environments on one graphics card reach 1,191. Robot arm depth camera 224 by 171; a one-number person
  detector; robot base commanded by linear and angular velocity. People walk by looping a single recorded
  walking cycle along planned waypoints. Scenes are from the hand-built HSSD set (37 training, 12 validation,
  10 test). https://arxiv.org/html/2310.13724
- Nuance: the simulator repository (habitat-sim) is archived; the Habitat-Lab repository, where the Habitat 3.0
  task code lives, shows no archive banner today. Its last commit (2026-05-07) adds a notice limiting support,
  and its last tag is v0.3.4 of the same day. https://github.com/facebookresearch/habitat-lab
- Not found: whether the robot's legs are simulated; any statement on reproducibility.

### E11 OmniGibson with BEHAVIOR-1K

- Confirmed: release v3.9.4 on 2026-10-30; commits on 2026-12-15; code licence MIT.
  https://github.com/StanfordVL/BEHAVIOR-1K/releases
- Confirmed: the project's page says Ubuntu 22.04 or newer, 32 GB of memory, an RTX 2070 or better, 8 GB of
  video memory or more. https://behavior.stanford.edu/getting_started/installation.html
- Confirmed: NVIDIA's page lists a GeForce RTX 4080 with 16 GB as the minimum, Ubuntu 22.04 or 24.04, and
  driver 595.58.03 for Linux. The page's wording for the driver is "Isaac Sim was tested on these driver
  versions"; it does not call it a minimum. It adds that cards with under 16 GB "may be insufficient to run a
  complex scene". https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html
- Confirmed: the setup script installs Isaac Sim 6.2.0, requires Python 3.12, makes Conda optional (a flag
  skips it), and asks the user to accept the NVIDIA licence and the dataset terms. It contains no sudo or apt
  step. The Isaac Sim 6.2.0.0 pip package (uploaded 2026-10-13) is for Python 3.12 on Linux with glibc 2.35 or
  newer; this workstation has glibc 2.39. https://pypi.org/project/isaacsim/
- Confirmed: the scan sensor is a 2-D lidar and occupancy grid sensor with defaults 0.05 m to 10 m, 360 degrees,
  1 degree per ray. No legged robot is shipped (wheeled bases, arms and mobile manipulators only) and no
  discrete action mode is documented. https://behavior.stanford.edu/omnigibson/robots.html
- Small point: the installation page still shows the command for v3.9.3.

### E14 ThreeDWorld

- Confirmed: last release v1.13.0 and last commit both 2024-05-31; licence BSD 2-clause; the documentation says
  "TDW needs an active X server, which requires sudo to start" and that the container route "can't use a GPU".
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/server.md
- Correction: this workstation has the Xvfb virtual display and its xvfb-run wrapper installed (/usr/bin/Xvfb),
  and a normal user can start them. That would give a display without root, with software rendering only. The
  documentation does not describe this route and it was not tried. The rejection still looks right (stale, not
  real places, slow without the graphics card), but "cannot run without root" is not established.

### E17 InternUtopia

- Confirmed: Isaac Sim 4.5.0; Ubuntu 20.04 or 22.04; Python 3.10; Conda; assets about 80 GB (a 500 MB minimum
  set exists); the scene set requires a completed user agreement form; code MIT, scenes CC BY-NC-SA 4.0;
  release 2.2.1 on 2025-09-04; last commit 2025-09-03.
  https://github.com/Sage-PhysicalAI/InternUtopia
- The older addresses (OpenRobotLab/GRUtopia and InternRobotics/InternUtopia) redirect to the address above.
- Not examined: sensors, the simulated people, behaviour on Ubuntu 24.04.

### E20 MuJoCo Warp and mjlab

- Correction (versions): MuJoCo Warp has numbered releases on GitHub and PyPI. Latest is 4.1.0, 2026-12-01;
  earlier 4.0.1 (2026-11-11) and 4.0.0 (2026-11-06). It needs Python 3.11 or newer.
  https://github.com/google-deepmind/mujoco_warp/releases and https://pypi.org/project/mujoco-warp/
- Correction (reproducibility): the MuJoCo Warp documentation says processor execution "is deterministic by
  default"; graphics-card execution is not deterministic by default; setting the model option
  "deterministic" gives "bitwise run-to-run reproducibility on the same GPU with the same nworld" (nworld is
  the number of parallel worlds), provided contact buffers do not overflow; and for an exact replay the solver's
  warm-start state must be restored along with positions and velocities.
  https://mujoco.readthedocs.io/en/latest/mjwarp/index.html
- Clarification: the restriction the survey quotes (deterministic only with sensors disabled) is a limit of
  Isaac Lab's own integration, which requires its "disable_sensors" setting for MuJoCo Warp on the graphics
  card. It is not a statement by MuJoCo Warp about itself.
  https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/reproducibility.html
- Correction (quadruped task): mjlab registers two Unitree Go1 walking tasks, on flat and on rough ground,
  both on the main branch and in the v1.6.1 tag.
  https://github.com/mujocolab/mjlab/tree/main/src/mjlab/tasks/velocity/config/go1
- Correction (gait download): the MuJoCo Playground repository keeps its original quadruped tasks in a folder
  named rss2025, and that folder contains trained policies as files, including go1_policy.onnx, with a script
  (play_go1_joystick.py) that runs the policy in ordinary processor MuJoCo from forward, sideways and turning
  velocity commands. The script takes those commands from a gamepad and opens a viewer window, so it would need
  adapting to take discrete actions and run headless. The readme says these older environments "are no longer
  uploaded to PyPI after playground==0.2.0", so they come from the repository or from that older package
  version.
  https://github.com/google-deepmind/mujoco_playground/tree/main/rss2025/mujoco_playground/experimental/sim2sim
- Confirmed: mjlab 1.6.1 is the newest numbered release (2026-11-15); both projects are Apache 2.0; mjlab needs
  Linux with an NVIDIA card and driver 580 or newer for training, Python 3.11 or newer; install is by uv or pip
  with no root step. https://mujocolab.github.io/mjlab/main/source/installation.html
- New facts worth knowing: the published mjlab 1.6.1 package pins the older MuJoCo Warp 3.11 line while its
  main branch targets 4.0.1. MuJoCo Warp's documentation says a single step "will be less performant" than
  ordinary MuJoCo and that ordinary MuJoCo is the better choice when one world is stepped at a time. For a
  single-agent run, ordinary MuJoCo on the processor is therefore both the faster and the deterministic option.
- Confirmed: the batch renderer lists Gaussian splat rendering and fisheye cameras with fields of view of 180
  degrees or more. https://github.com/google-deepmind/mujoco_warp
- Not found: a documented horizontal 360-degree lidar ray pattern in mjlab (a "ring" pattern exists but is shown
  only for sampling terrain height); video memory needed for training; cost of one tick for one world.

### E23 Genesis World

- Confirmed: version 1.5.1 on 2026-12-11; eight releases from 1.4.2 (2026-09-23) to 1.5.1; Apache 2.0; Python
  3.12 to 3.14. https://pypi.org/project/genesis-world/
- Correction (reproducibility): the initialisation guide documents a seed and a deterministic mode. Quoted:
  "use_deterministic_algorithms=True guarantees that a scene replays a rollout identically"; "every step
  reproduces the previous run bit-for-bit on a given machine"; the default turns this mode on unless the
  performance mode is selected; "Where determinism must hold, use gs.cpu"; "GPU backends support determinism
  only partially". https://genesis-world.readthedocs.io/en/latest/user_guide/configuration/initialization.html
- Confirmed: the install guide's only root step for Linux is installing the NVIDIA graphics library package
  (for driver 580, the package libnvidia-gl-580). This workstation already has those libraries
  (libEGL_nvidia.so.580.178.04 and its registration file), so that step is not needed here.
- Confirmed: ray sensors named Lidar and DepthCamera with spherical, pinhole, grid and user-defined patterns,
  minimum and maximum range. A single horizontal ring is not shown, though the spherical pattern takes a
  horizontal and vertical ray count.
  https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/raycaster.html
- Clarification: in the lidar example the Unitree Go2 body is placed by setting its position and orientation
  each step. It does not walk. The walking example is a training script (go2_train.py); no trained walking
  policy file was found in the examples folder.
- New fact: the photorealistic renderer named Nyx is a separate pip package (gs-nyx 0.1.12, 2026-12-05), built
  for Linux with glibc 2.34 or newer, and it needs a graphics card capable of ray tracing.

### E26 CoppeliaSim

- Confirmed: version V4.11.0 rev0 (no date shown); downloads offered for Ubuntu 24.04 and 26.04; the
  educational edition is "exclusively available for use by students, teachers and professors of schools and
  universities"; the Lite and Pro editions list headless operation and commercial use; Pro is priced on request.
  https://www.coppeliarobotics.com/
- Confirmed: the Python client turns on stepping and then advances the simulator one step per call.
  https://manual.coppeliarobotics.com/en/zmqRemoteApiOverview.htm
- Not checked: whether the simulator can be loaded inside the Python process; reproducibility; Lite price.

### E29 O3DE

- Correction: version 26.10 was released on 2026-11-20 (tag 2610.0). Version 26.05 is tagged 2026-05-27.
  https://github.com/o3de/o3de/releases
- Confirmed: licence is Apache 2.0 or MIT, at the user's choice.
- Confirmed: the robotics add-on supports ROS 2 Humble, Jazzy, Kilted and Lyrical, assumes a "desktop"
  installation of ROS 2, and lists further ROS packages to install with sudo apt.
  https://docs.o3de.org/docs/user-guide/interactivity/robotics/project-configuration/
- Not found: a way to step it from Python; hardware requirements.

### E32 Habitat-Sim with scanned or published meshes

- Confirmed: the repository was archived on 2026-10-26 and is read-only. The readme opens with "Beyond v0.3.4
  this project is no longer receiving official active development or maintenance by Meta internal teams".
  Licence MIT. https://github.com/facebookresearch/habitat-sim
- Release facts: v0.3.4 exists as a tag dated 2026-05-07. The Releases page marks v0.3.3 as "Latest"; the
  release feed dates it 2026-02-12, while the v0.3.3 package in the stable channel was built on 2025-01-27.
  Those two dates disagree and the reason was not established. The survey files in this directory differ on
  which is "the last release" (one says v0.3.4, one says v0.3.3); both readings come from this.
- Correction (prebuilt packages). Stable channel named aihabitat, 64-bit Linux: the newest habitat-sim is
  0.3.3, in four variants (with or without a display, with or without physics), every one for Python 3.9 only.
  There is no 0.3.4 package. https://conda.anaconda.org/aihabitat/linux-64/repodata.json
- Correction (nightly packages). Channel named aihabitat-nightly: 14 builds dated 2026-10-25 and 2026-10-26,
  labelled 0.3.3.2026.10.26, for Python 3.10 and 3.11, including the headless variant with physics. No Python
  3.12 build. https://conda.anaconda.org/aihabitat-nightly/linux-64/repodata.json
- Correction (pip). The package habitat-sim-uv-wheels-experimental describes itself as an "unofficial community
  build" containing the "same code as official v0.2.2", made for another research project. Its latest file
  (0.2.2a2, 2025-11-09) is for Python 3.13 only. The package named habitat-sim on PyPI holds a single 2023 file
  for Apple computers. Neither gives the current simulator on Linux.
  https://pypi.org/project/habitat-sim-uv-wheels-experimental/
- Confirmed: a source build asks for system packages by sudo apt (JPEG, GL, EGL and X development files). On
  this workstation the X headers are present but the EGL, GL and JPEG headers are absent.
  https://github.com/facebookresearch/habitat-sim/blob/main/BUILD_FROM_SOURCE.md
- Correction (sensors): besides the ordinary camera, the simulator has fisheye and equirectangular (full
  panorama) sensors, and its settings and tests include a panorama depth sensor ("equirect_depth_sensor"). No
  lidar sensor exists. A 2-D lidar scan can therefore be taken as one horizontal row of the depth panorama;
  that last step is my inference and was not tried.
- Confirmed speed wording: "several thousand frames per second (FPS) running single-threaded" on a Matterport3D
  scene, and over 8,000 steps per second for a robot in the ReplicaCAD apartment with one 128 by 128 colour and
  depth image and physics per step. The readme names "quadrupeds like AlienGo" among robots loaded from URDF.
- What this means for installing: the workable route is a user-space Conda-style tool (none is installed) with
  the nightly build for Python 3.10 or 3.11. The experiment platform would need to run on one of those two
  Python versions, or talk to the simulator in a second process.

### E35 Habitat-GS

- Confirmed: accepted to ECCV 2026; paper submitted 2026-04-14, revised 2026-09-12; last commit 2026-12-12; no
  tagged releases. https://github.com/zju3dv/habitat-gs and https://arxiv.org/abs/2604.12626
- Confirmed: licence "Project Registration License (PRL) v1.0". Research, education, evaluation and personal
  use need no registration; use by an organisation as part of a project requires a registration form asking for
  the organisation, a contact name and email, the project name and a description.
- Confirmed figures from the paper (one RTX 4090, 256 by 256): 159.2 frames per second at 300 thousand
  Gaussians, 44.52 at 7 million, 37.74 with five avatars in a scene of about 2 million; video memory 3.3 GB to
  7.5 GB across the table. Splat geometry "is unsuitable for direct collision detection"; avatars follow
  pre-computed paths and reacting to the agent "is left to future work"; handling splat objects is future work.
  The paper says nothing about reproducibility. https://arxiv.org/html/2604.12626v2
- Correction (scene mix): the dataset as shipped today has 129 scenes: 65 that the authors reconstructed
  themselves and 64 from InteriorGS (110 for training, 19 for validation). That is close to one to one. The
  "4:1" figure is from the paper's experiment set of 120 scenes, and the text read did not say which side of the
  ratio was synthetic. https://huggingface.co/datasets/RukawaY/gs_scenes
- Confirmed install: a Conda environment with Python 3.12, then a source build of the modified simulator with
  graphics-card support turned on. This is the same source build that needs the missing headers (see E32).
- Not checked: how many of the 65 self-reconstructed scenes are captures of real places.

### E38 GaussGym

- Confirmed: last commit 2025-10-30; the setup script installs Miniconda in the home directory and downloads
  Isaac Gym Preview 4; NVIDIA's page calls Isaac Gym "legacy software" that "is no longer supported"; robots are
  Unitree A1 and Go1, ANYmal C and a humanoid; "Provide pre-trained policies" is an open to-do item.
  https://github.com/escontra/gauss_gym and https://developer.nvidia.com/isaac-gym
- Correction: the readme says scene download "requires HF login", but the Hugging Face index reports the
  project's scene datasets as not gated.
- Not checked: Isaac Gym on Ubuntu 24.04 with this graphics card and driver.

### E41 Scaniverse

- Confirmed on the vendor page: web, iOS and Android; splats export as SPZ or PLY, meshes as GLB or USDZ.
  https://nianticspatial.com/products/scaniverse
- The page links to "Plans for teams and enterprises". It does not state that the app is free or that
  processing is on the device, so those two claims remain unconfirmed from a primary source.

### E44 VR-Robo

- Correction: last commit is 2025-06-20 (the survey could not establish it). Licence MIT. Code released
  2025-06-14. Task names confirm a Unitree Go2. https://github.com/zst1406217/VR-Robo
- Correction: its install instructions pin Isaac Sim 4.2.0.2 and Isaac Lab 1.3.0 in a Python 3.10 Conda
  environment, plus a second Python 3.8 Conda environment for the renderer. The 16 GB and driver 595 figures
  belong to Isaac Sim 6 and do not describe this dependency.
- New fact: a trained checkpoint for the Go2 task is included in the repository.
- Not checked: Isaac Sim 4.2's own requirements (NVIDIA's page for that version returned "not found").

### E47 LucidSim

- Confirmed: last commit 2024-11-15; MIT; "Training code is not yet included"; Conda with Python 3.10 and old
  gym pins. https://github.com/lucidsim/lucidsim

### E50 NeRF2Real

- A search found the paper and project page but no code repository, which matches the survey.

### E56 Aria Digital Twin

- Confirmed: the dataset page says 200 sequences, about 400 minutes, 2 scenes, 398 objects of which 74 are
  dynamic; the tools documentation says 236 sequences. Access is by submitting an email address and accepting
  the dataset licence. https://www.projectaria.com/datasets/adt/ and
  https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset
- Confirmed: reader package projectaria-tools 2.4.1, uploaded 2026-12-03, Apache 2.0, with generic Linux builds
  for Python 3.10 to 3.13. https://pypi.org/project/projectaria-tools/
- Object models are downloadable; room models are not mentioned on the pages read.

### E59 GrandTour

- Confirmed: 49 missions, over 10 km and over 5 hours; ANYmal D quadruped; three lidars at 10 Hz; depth
  cameras at 15 Hz; inertial units from 100 to 500 Hz; 12 joint encoders; an "Operator-issued twist command" is
  recorded (no rate given); people and cars appear in several missions. https://arxiv.org/html/2602.18164
- Correction: the paper says "Each mission spans 3 min to 7 min". The survey's "3 to 16 minutes" was not found.
- Correction: the Hugging Face index reports 2,676,910,076,020 bytes stored (2.68 TB), not 2.11 TB.
  https://huggingface.co/datasets/leggedrobotics/grand_tour_dataset
- Confirmed: the dataset is not gated on Hugging Face and its card says MIT, while the project page says the
  data is CC BY-SA 4.0 and the software MIT. The ROS 1 recordings need a registration form.
  https://grand-tour.leggedrobotics.com
- Activity: Hugging Face copy last modified 2026-11-02; repository last commit 2026-08-17; converters from the
  ROS 1 format to the ROS 2 format were announced 2026-01-21, with a ROS 2 version "available soon".
- Note: the repository readme says that for its 2026 localisation competition one inertial unit's stream "is
  redacted and unavailable". Whether that affects the general download was not established.

### E62 RECON

- Confirmed: one 50 GB archive; MIT licence. https://sites.google.com/view/recon-robot/dataset
- Correction: the cut-down copy (18.73 GiB, 11,834 episodes, 120 by 160 images) stores each action as a
  2-number position (and a variant with heading), not as a commanded velocity.
  https://www.tensorflow.org/datasets/catalog/berkeley_gnm_recon
- Not confirmed: whether the original archive stores commanded velocities, and its file format.

### E65 TartanDrive 2.0

- Confirmed: "seven hours of data at speeds of up to 15m/s", three lidars added; repository MIT; converted copy
  is CC BY 4.0, 13.3 GB, 55 episodes, 123,786 frames, 10 frames per second, with the action taken from a
  channel named "cmd" (linear and angular velocity) in the original recordings.
  https://huggingface.co/datasets/apairo-robotics/tartandrive_offroad
- Filled in: repository last commit 2026-02-10; its readme still says "Documentation is in progress".

### E68 EgoWalk

- Confirmed: 50 hours; indoor and outdoor; depth and odometry come from the camera vendor's software, and the
  dataset card warns that odometry sometimes fails or restarts from zero.
- Correction: all three Hugging Face datasets carry the MIT licence. The raw recordings need access terms
  accepted (granted automatically); the processed trajectories are open.
  https://huggingface.co/datasets/EgoWalk/trajectories
- Correction: the processed trajectories were updated 2026-04-17 and the paper was revised 2026-04-19.

### E71 MIT Stata Center dataset

- Confirmed: 38 hours, 42 km, over 2.3 TB, about 2 cm position ground truth, CC BY 3.0, and the notice "this
  dataset is now inactive" with known timing and calibration faults. https://projects.csail.mit.edu/stata/
- The downloads page exists; no file link was verified to work.

### E74 Small quadruped recordings

- Only the Unitree Go2 set was checked: 22 sequences on a university campus; a 16-beam lidar, the robot's
  inertial unit and low-level state (joints, foot force) at about 500 Hz; no camera; ground truth from a
  surveying instrument; ROS 1 recording files on Google Drive (the sample file is 12.1 GB for 20 minutes). The
  recorded topics are sensor and state streams; no separate command stream is listed. Readme last edited
  2026-02-14. https://github.com/EN3D-Lab/Quadruped-SLAM-dataset
- The other three sets and all four licences were not checked.

### E77 Nymeria

- Confirmed: 300 hours, 264 people, 47 houses and 3 outdoor sites, 15-minute recordings, CC BY-NC 4.0, access
  by submitting an email address. https://www.projectaria.com/datasets/nymeria/
- Correction: the repository readme says the original and the extended dataset "each provide 1100 sequences",
  about 80 TB per dataset, while the dataset page says 1,200 sequences. The readme's note fixing missing data is
  dated 2026-06-25. https://github.com/facebookresearch/nymeria_dataset

### E80 Aria Gen 2 Pilot Dataset

- Confirmed: 12 sequences with 4 people each; colour at 10 frames per second, four grey cameras at 30, two
  inertial units at 800 Hz, GPS at 1 Hz; computed depth; CC BY-NC 4.0; email required. Eye cameras run at 5
  frames per second. https://www.projectaria.com/datasets/gen2pilot/
- Confirmed: the tools page lists Ubuntu 20.04 and 22.04 and Python 3.8 to 3.12. Ubuntu 24.04 is not listed,
  but the reader's package files are generic Linux builds, so this is unlikely to be an obstacle (not tried).

### E83 EPIC-KITCHENS-100

- Confirmed: 100 hours, 45 kitchens, 4 cities, about 20 million frames; gyroscope and accelerometer only in the
  extended part; about 740 GB and 1.1 TB compressed; CC BY-NC 4.0; challenges opened February 2026.
  https://epic-kitchens.github.io/2026

### E86 Visual Experience Dataset

- Confirmed: 717 sessions, about 244 hours, 56 people aged 7 to 46, 351 indoor and 278 outdoor sessions; world
  camera 30 Hz at 2048 by 1536; eye cameras 120 frames per second; head tracking 200 Hz; CC BY 4.0.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11466363/
- Correction: the paper says the videos on Databrary are viewable by "researchers who have a Databrary
  account"; gaze, odometry and inertial files are on the Open Science Framework with no restriction noted.
- Not checked: what obtaining a Databrary account requires. The volume page could not be read.

### E89 Egocentric-10K

- Confirmed: 10,000 hours, 192,900 clips, median 180 seconds, 1080p at 30 frames per second, 128 by 67 degrees,
  no audio, Apache 2.0, conditions must be accepted after logging in. The card says 16.4 TB; the index reports
  18.04 TB, which is the same quantity in the other unit convention.
  https://huggingface.co/datasets/builddotai/Egocentric-10K

### E92 Hiwonder ROSpider

- Confirmed from the store listing: created 2026-01-29, published 2026-02-06; 799.99 to 999.99 USD without a
  computer; Standard kit 1,189.99 with Raspberry Pi 5 (8 GB) and 1,499.99 with Jetson Orin Nano Super (8 GB);
  top price 2,449.99; battery life 60 minutes; Ubuntu 22.04.5 with ROS 2 Humble; lidar named "STL-19P D500".
  https://www.hiwonder.com/products/rospider.json
- Confirmed from the manual: lidar named LD19 (the store's name differs); depth camera named both "Orbbec
  Aurora 930" and "Deptrum Aurora 930 series", working distance 30 to 300 cm; QMI8658 inertial sensor; 24 bus
  servos; the Starter kit has a single-lens camera and the other three kits have the depth camera.
  https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/1_ROSpider_User_Manual.html
- Confirmed: the walking call takes gait, stride, height, direction (0 to 360 degrees), rotation, time per step
  (default 1 second) and a step count; the inertial sensor is on /ros_robot_controller/imu_raw. The page
  contradicts itself on gait numbering, the default direction and the meaning of the rotation value.
  https://wiki.hiwonder.com/projects/ROSpider/en/jetson-nano-version/docs/2_Motion_Control_Course.html
- Confirmed: the robot model is rospider_description/urdf/rospider.xacro, with lidar, inertial sensor and depth
  camera parts.
- Not reached (pages cut off): whether a standard velocity topic exists; the servo position range; what the
  Gazebo lesson actually runs; where the model file is hosted.

### E95 Unitree Go2

- Confirmed: Air 1,600, Pro 2,800, X 4,500 USD, EDU by quote; all about 15 kg; all have the L2 lidar (360 by 96
  degrees, 0.05 m minimum) and a wide-angle camera; depth camera and foot force sensors only on EDU; programming
  access full on EDU, partial on X, none on Air and Pro. https://www.unitree.com/go2
- Confirmed: the unofficial ROS 2 driver's readme says that from firmware 1.1.15 a per-device key is required.
  Its licence is BSD 2-clause. Last commit 2026-07-13. https://github.com/abizovnuralem/go2_ros2_sdk
- Correction: the official Python kit requires cyclonedds exactly 0.10.2. PyPI has prebuilt Linux files for
  that version for Python 3.7 to 3.10 and none for 3.11 or later. This workstation has Python 3.10, so no source
  build is needed there. https://pypi.org/project/cyclonedds/0.10.2/
- Correction: "no tagged releases" is true of the Python kit and the simulator repository but not of the C++
  kit, whose latest tag is v2.0.2 (2025-07-07). https://github.com/unitreerobotics/unitree_sdk2
- Related: a trained walking policy and task exist for the older Go1 model (see E20), not for the Go2.

### E98 Hiwonder PuppyPi

- Confirmed: 720 g; 8 servos; 480p camera; 7.4 V 2200 mAh battery; ROS 2 only with the Raspberry Pi 5; the
  simulation lesson only displays the model. Store prices today: Standard kits 589.99 to 979.99, Advanced kits
  629.99 to 1,019.99, Pro kits 829.99 to 1,219.99, Pro Ultimate kits 889.99 to 1,279.99.
  https://www.hiwonder.com/products/puppypi.json
- Possible small error: if the Advanced kit has no lidar (not verified), prices without lidar reach 1,019.99
  rather than 979.99.

### E101 TurtleBot3

- Confirmed: LDS-02 lidar on both models; 0.22 and 0.26 m/s; camera only on the Waffle Pi; Raspberry Pi 4; 2.5
  and 2 hours per charge; the manual site says it "has moved" to a new documentation site.
  https://emanual.robotis.com/docs/en/platform/turtlebot3/features/
- Confirmed: simulation package version 2.3.7 (2025-06-27) is released for ROS 2 Jazzy, Kilted, Lyrical and
  Rolling, and 2.3.8 (2025-07-10) for Humble. The simulation repository's last commit is 2025-06-27; the main
  robot repository released 2.4.0 on 2026-12-10. https://index.ros.org/p/turtlebot3_simulations/
- Not checked: prices.

## Facts read from the workstation today

These decide several verdicts above, so they are listed once here.

- Graphics card: NVIDIA GeForce RTX 4070 SUPER, 12,282 MiB, driver 580.178.04.
- System: Ubuntu 24.04.5, kernel 5.15.0-194, glibc 2.39.
- Free disk: 902 GB on the partition that holds the home directory.
- Python 3.10, 3.11 and 3.12 are all present, with uv and pip.
- NVIDIA's off-screen graphics libraries (EGL and Vulkan) are installed and registered.
- Development headers: X11 present; EGL, GL and JPEG absent. This is what blocks source builds of Habitat-Sim.
- The CUDA 12.8 toolkit is installed, with its compiler on the path. cmake is present; ninja is not.
- Xvfb and xvfb-run (a virtual display any user can start) are installed. The real display server is not.
- Not installed: Docker, Podman, Conda, micromamba, pixi, ROS 2, Gazebo, pigz.

## What was not done

- Nothing was installed or run, so no "runs here" verdict is proven.
- GitHub's programming interface was unavailable (its anonymous request allowance was used up), so repository
  facts come from the public pages and feeds. Whether a repository is archived was therefore read from the
  banner on its page, not from the interface.
- Prices from third-party guides, the three smaller quadruped datasets, and anything behind a login were not
  checked.
