# The MuJoCo plugin for Unity: fact check (2026-12-19)

Scope: the official MuJoCo plugin for Unity (the `unity/` directory of the google-deepmind/mujoco
repository), which lets the Unity Editor and player use MuJoCo as the physics engine. The question
is whether it would give a small legged robot simulation Unity's rendering, worlds and audio while
keeping MuJoCo physics, and whether it is sound to build on. Target setup: MuJoCo 4.2 driven from
Python, one environment stepped tick by tick, no display, Ubuntu 24.04, one RTX 4070 SUPER, no
root.

Method: web research only, pages read on 2026-12-19 and 2026-12-20. Nothing was installed or run.
Every claim carries the URL it was read from. "(search summary)" means only a search-result
snippet was seen, not the page. "Inference" marks a conclusion drawn here that no page states.
Findings about Unity itself (license, Asset Store terms, display requirement, ML-Agents, stale
robotics packages) are in 61-unity-check.md and are not repeated; section 9 says what the plugin
changes about them.

---

## 1. Short answers

| Question | Short answer |
|---|---|
| 1. Status | Still in the repository, version-bumped with every MuJoCo release (package 4.2.1). Fixes arrive mostly as outside pull requests. No continuous-integration job compiles or tests it. Does not compile on Unity 6000.5 or 6000.6; reported working on Unity 6000.3. No support label; a collaborator calls it "still not fully mature". |
| 2. What it does | Imports MJCF into Unity GameObjects; Unity's FixedUpdate calls one `mj_step` per fixed tick, then the plugin writes transforms. Height fields, actuators, most sensors and MJCF cameras import. MuJoCo plugins, lights, keyframes, flex and eight sensor types do not. Determinism is not documented. |
| 3. Python control | Unity owns the step loop. The documented bridge is ML-Agents; community examples exist (reinforcement-learning training only). No DeepMind example of Python-driven stepping. |
| 4. Platform | Linux install steps are documented and Linux player builds are reported. Nothing plugin-specific about running without a display. |
| 5. Sensors through Unity | Color: Unity cameras. Depth: not provided by the plugin. Audio: never mentioned by the plugin; Unity allows one AudioListener per scene; no MuJoCo contact events for triggering sounds; frame-locked audio capture exists (AudioRenderer) but only for the single main mix. |
| 6. Who uses it | A small circle: VR humanoid character animation, a VR prosthesis study, a teleoperation thesis, student projects. No legged-robot perception work and no audio use found. |
| 7. Alternatives | Unreal Robotics Lab (URLab) is the most active MuJoCo-in-a-game-engine project, but alpha, Unreal 5.7 only, no audio mentioned. Godot bindings are tiny hobby projects. Blender tool is an exporter only. Omniverse runs MuJoCo Warp through Newton, not C MuJoCo. |

---

## 2. Current status

### In the repository

- The `unity/` directory exists on `main` with `Editor/`, `Runtime/`, `Tests/`, `README.md`,
  `CHANGELOG.md` and `package.json`. https://github.com/google-deepmind/mujoco/tree/main/unity
- `package.json`: name `org.mujoco`, version 4.2.1, author Google DeepMind, license Apache-2.0,
  no package dependencies.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/package.json
- The repository README lists "C# bindings and Unity plug-in" among the first-party bindings,
  beside Python and JavaScript/WebAssembly. It names no Unreal, Godot, Blender or Omniverse
  binding. https://raw.githubusercontent.com/google-deepmind/mujoco/main/README.md
- The documentation page describes it as allowing "the Unity Editor and runtime to use the MuJoCo
  physics engine"; it "relies on Unity for most aspects -- assets, game logic, simulation time".
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/unity.rst

### Commits

- The plugin's version number is bumped with every MuJoCo release: 4.0.x on 2026-11-03/06/11,
  4.1.0 on 2026-11-30, 4.2.0 on 2026-12-14, 4.2.1 on 2026-12-16.
  https://github.com/google-deepmind/mujoco/commits/main/unity/Editor
- The newest commits listed for `unity/` (2026-12-18 and 2026-12-19) carry engine-feature titles
  such as "Add twelve procedural builtin textures and shared modifiers". Inference: these touch
  the generated C# bindings file, not plugin logic; not checked commit by commit.
  https://github.com/google-deepmind/mujoco/commits/main/unity
- Commits to the plugin's own components in 2026: restoring a removed "passive" option (March),
  deterministic ordering and a clearer missing-mesh error (May), import fixes for hinge and slide
  references and the joint-axis default (August to October), a height-field terrain menu
  (2026-10-23), a height-field mesh-filter fix (2026-10-28). Most are merged pull requests from
  outside contributors (Balint-H, joanllobera, sylvesterkaczmarek, Liuweixian, njfletcher215,
  ingyukoh). https://github.com/google-deepmind/mujoco/commits/main/unity/Runtime/Components
- The plugin's own `CHANGELOG.md` stops at version 2.1.2, dated 2022-03-15.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/CHANGELOG.md
- The main MuJoCo changelog, from the upcoming version back through 4.2.0 (2026-12-16), 4.1.0
  (2026-12-01), 4.0.0 (2026-11-06) and 3.17.0 (2026-10-22), contains no entry mentioning Unity.
  Older sections were not read.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/changelog.rst
- The MuJoCo 4.0 announcement (2026-11-07) does not mention the Unity plugin.
  https://github.com/google-deepmind/mujoco/discussions/3773

### Support status

- Neither the plugin README nor the documentation page gives a support label (supported,
  experimental or community). https://github.com/google-deepmind/mujoco/tree/main/unity and
  https://mujoco.readthedocs.io/en/stable/unity.html
- The repository as a whole "is not an officially supported Google product".
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/README.md
- Balint-H, who carries the Collaborator badge and answers most Unity questions, wrote on
  2025-01-31 that the plugin is "still not fully mature" and that he keeps finding missing or
  broken features. He also said performance is below a C++ or parallel JAX implementation.
  https://github.com/google-deepmind/mujoco/discussions/2397
- On 2026-12-05 a DeepMind maintainer (yuvaltassa) asked Balint-H whether he still uses Unity;
  the answer was occasionally, for student projects. Four days earlier the same maintainer asked
  an outside contributor (M-Colley) to take on the missing-sensors work "since he seems to care
  about Unity". https://github.com/google-deepmind/mujoco/issues/124
- Inference: the plugin is kept in the tree and version-bumped by DeepMind, but feature work and
  bug fixing are done by a handful of outside contributors.

### No automated testing, and open correctness bugs

- Issue opened 2026-12-01: "No job in `.github/workflows/build.yml` compiles or tests code under
  `unity/`", because compiling it needs a licensed Unity installation. The same issue reports:
  the equality-constraint data stride was still 11 after MuJoCo 3.17.0 changed it to 12, so every
  equality after the first reads the wrong data; nine structs in the generated C# bindings differ
  in layout from the C headers (example: `mjvGeom` is 256 bytes in C and 356 in C#); and with a
  mismatched native library the bindings "read wrong values and raise no error". Fixes are open
  pull requests. https://github.com/google-deepmind/mujoco/issues/4029
- Open pull requests from the same contributor, all opened 2026-11-30 to 2026-12-04 and none
  merged when read: equality stride (#4017), library-versus-bindings version check (#4018),
  bindings generator layouts (#4038), missing sensors (#4036), Unity 6000.5 compile fix (#4027),
  and others. https://github.com/google-deepmind/mujoco/pulls?q=is%3Apr+unity+sort%3Aupdated-desc
- Two plugin tests fail at random (issue opened 2026-03-12 on Unity 6000.3.10f1, still open).
  https://github.com/google-deepmind/mujoco/issues/3175

### MuJoCo versions

- The documentation tells users to check out the git tag matching the MuJoCo release they
  downloaded, because the `main` branch "may not be compatible with the most recent release binary
  of MuJoCo". The stable page's file names refer to 4.2.0 (`libmujoco.so.4.2.0`).
  https://mujoco.readthedocs.io/en/stable/unity.html
- So MuJoCo 4.2 is nominally supported: the package is numbered 4.2.1 and the documentation is
  written for 4.2.0. No report of anyone running the plugin with MuJoCo 4.x was found; the newest
  dated user report found is a paper submitted 2026-10-19 (before 4.0.0) that does not state its
  MuJoCo version. https://arxiv.org/html/2610.26278v1

### Unity versions

- The only Unity version the documentation names is "Unity version 2020.2 and later", for the
  automatic copy of the native library. https://mujoco.readthedocs.io/en/stable/unity.html
- Unity 6000.3 (the 6.3 LTS line): used by the collaborator (6000.3.10f1, March 2026) and by a
  2026 paper (Unity 6.3.3f1). https://github.com/google-deepmind/mujoco/issues/3175 and
  https://arxiv.org/html/2610.26278v1
- Unity 6000.5 and 6000.6: the package does not compile. `Object.GetInstanceID()` became compile
  error CS0619 there, and the plugin calls it in `MjScene.CreateScene` and `MjMeshFilter.Update`.
  The fix (pull request #4027, opened 2026-12-01) was open with no review when read; its author
  tested natively only on Unity 6000.6.7f1. https://github.com/google-deepmind/mujoco/pull/4027
- The matching issue, "Unity 6.6 support", has been open since 2026-09-23; a user asked for an
  update on 2026-12-17. https://github.com/google-deepmind/mujoco/issues/3615
- A user who updated an older project to Unity 6 reported in December 2025 that "it won't build
  anymore" and the editor crashes on Play; nobody answered.
  https://github.com/google-deepmind/mujoco/discussions/2983
- Rendering pipelines: "Unity importer creates URP-incompatible materials that render magenta" is
  an open bug (opened 2026-05-15, updated 2026-12-04), and support for HDRP and URP default
  materials has been an open request since January 2024.
  https://github.com/google-deepmind/mujoco/issues?q=is%3Aissue+unity+sort%3Aupdated-desc

---

## 3. What it does

### Importing MuJoCo models

- Import is a menu command in the Editor ("Import MuJoCo Scene" under Assets). The importer first
  loads and saves the file through MuJoCo, which validates it and resolves `<include>` elements.
  Default classes are flattened into per-component values and the class structure is discarded.
  https://mujoco.readthedocs.io/en/stable/unity.html
- A second importer can run at play time but ignores all assets, including collision meshes and
  visuals. https://mujoco.readthedocs.io/en/stable/unity.html
- The expanded model can be exported back out (Asset > Export MJCF), per the collaborator.
  https://github.com/google-deepmind/mujoco/discussions/2396
- After import the model is a hierarchy of Unity GameObjects carrying MuJoCo components; at play
  time the plugin regenerates one MJCF document from that hierarchy and compiles it.
  https://mujoco.readthedocs.io/en/latest/unity.html

### Which MuJoCo features import (from the importer source on `main`)

All of this subsection: https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/Runtime/Importer/MjcfImporter.cs

- Handled: bodies (including mocap bodies), geoms, sites, inertials, joints (hinge, ball, slide,
  free), actuators (every actuator element becomes one component), tendons (fixed and spatial),
  equalities (connect, weld, joint, tendon), contact excludes, and the option/size/custom blocks.
- Cameras: an MJCF `<camera>` becomes an ordinary Unity Camera. There is no MuJoCo camera sensor;
  all rendering is Unity's.
- Not handled: lights, keyframes, flex and flexcomp, composite, replicate, frame, skin (ignored
  or logged as unsupported); contact pairs other than exclude; other tendon types.
- Sensors handled: actuator, joint, subtree, touch, rangefinder, accelerometer, velocimeter,
  force, torque, gyro, magnetometer, frame sensors and user sensors.

Further limits from the documentation and tracker:

- Not implemented as sensors: tendonpos, tendonvel, ballquat, ballangvel, tendonlimitpos,
  tendonlimitvel, tendonlimitfrc, and user. The issue tracking this dates from 2022-02-02 and is
  still open, with a pull request in review. https://mujoco.readthedocs.io/en/stable/unity.html
  and https://github.com/google-deepmind/mujoco/issues/124
- Height fields are "represented in Unity through terrain gameobjects", kept in sync with the
  simulation. https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/unity.rst
  Height-field bugs were being fixed as late as October 2026 (wrong vertical scaling, an import
  crash). https://github.com/google-deepmind/mujoco/issues?q=is%3Aissue+unity+sort%3Aupdated-desc
  and https://github.com/google-deepmind/mujoco/pulls?q=is%3Apr+unity+sort%3Aupdated-desc
- MuJoCo engine plugins: "The current version of the Unity package does not support loading MJCF
  scenes that use MuJoCo plugins". https://mujoco.readthedocs.io/en/latest/unity.html
- Mesh collision uses the convex hull; skewed cylinders and capsules are not supported for
  collision. https://mujoco.readthedocs.io/en/stable/unity.html
- No trigger volumes: "The plug-in doesn't support collision detection without physical
  presence". https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/unity.rst
- Editing the scene at run time is expensive: adding or removing a MuJoCo component triggers a
  full scene recreation, and changing component fields at run time has no effect until then.
  https://mujoco.readthedocs.io/en/latest/unity.html

### Stepping

- Unity owns the clock. `MjScene.FixedUpdate()` calls `mj_step` and then writes each GameObject's
  state. The MuJoCo timestep is read from Unity's Time settings (Fixed Timestep), and gravity
  from Unity's physics settings. https://mujoco.readthedocs.io/en/latest/unity.html
- Order inside one fixed tick, from the source: a pre-update event, then one `mj_step` (or
  `mj_step1`, a control callback, `mj_step2` when a control callback is subscribed), then a check
  that turns MuJoCo warnings into exceptions, then the transform sync, then a post-update event.
  There is no sub-step setting: one MuJoCo step per Unity fixed tick.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/Runtime/Components/MjScene.cs
- Rate: whatever Fixed Timestep is set to. An open issue uses 0.002 s (500 Hz) as its example and
  notes that at that rate with a 72 Hz display every transform is written about 7 times per
  rendered frame, and that these writes cost more than the physics step on a 110-body humanoid in
  the Editor. https://github.com/google-deepmind/mujoco/issues/4028
- Faster than real time: the collaborator says raising Unity's time scale works, estimates 2x to
  3x for a single-environment scene, and himself keeps time scale at 1 and runs many parallel
  environments. https://github.com/google-deepmind/mujoco/discussions/2502 and
  https://github.com/google-deepmind/mujoco/discussions/2333
- Unity's Time Scale setting: "A value of 1 means real-time".
  https://docs.unity.com/en-us/engine/6000.3/manual/unity-editor/editor-settings-reference/comp-manager-group/class-time-manager

### Determinism

- The documentation does not use the word. https://mujoco.readthedocs.io/en/latest/unity.html
- Until 2026-09-08 the order in which top-level objects were written into the generated model was
  arbitrary from run to run (two tests passed about half the time). The fix orders them by Unity
  instance ID. https://github.com/google-deepmind/mujoco/issues/3175 and
  https://github.com/google-deepmind/mujoco/pull/3267
- That fix relies on the call that Unity 6000.5 turned into a compile error, and the Unity 6.6
  issue says the replacement ID is not guaranteed to increase monotonically.
  https://github.com/google-deepmind/mujoco/issues/3615
- A user who replaced the FixedUpdate step with a manually called copy found each mode repeatable
  on its own, but the two modes gave different results; the cause was not identified.
  https://github.com/google-deepmind/mujoco/discussions/2502
- A 2026 paper that compared the same policy across MuJoCo in Python and MuJoCo in Unity calls the
  remaining difference negligible after tuning, and notes the Unity difference "was significant
  while debugging". It reports no determinism test. https://arxiv.org/html/2610.26278v1
- The collaborator's caution for moving a policy into Unity: Unity's physics settings (timestep,
  solver, iterations) must match the training setup.
  https://github.com/google-deepmind/mujoco/issues/2044
- Array order is meant to match Python MuJoCo, but element names get a suffix in Unity and some
  Unity conditions can reorder components. https://github.com/google-deepmind/mujoco/discussions/2396

---

## 4. Control from Python

- Design: the documentation contrasts this plugin with the older Roboti plugin, where an external
  Python process stepped the physics and Unity only drew. Here Unity advances the physics.
  https://mujoco.readthedocs.io/en/latest/unity.html
- The documentation's wording on external control is tentative: "It should be possible to use our
  plug-in while an external process 'drives' the simulation" (by writing joint positions, calling
  `mj_kinematics`, syncing transforms, and letting Unity render). No example is given.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/unity.rst
- The documented communication route is ML-Agents: "In order to establish communication with an
  external process, you can use Unity's" ML-Agents package.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/unity.rst
- Examples of Python-side use, all reinforcement-learning training through ML-Agents:
  - mj-unity-tutorial (Balint-H): cart-pole with ML-Agents; ships MuJoCo 3.2.4 binaries; "only
    been tested on Windows so far"; "still in very early development"; 88 stars.
    https://github.com/Balint-H/mj-unity-tutorial
  - modular-agents (Balint-H): humanoid control environments built on the plugin; Apache-2.0; 38
    stars. https://github.com/Balint-H/modular-agents Its examples advise training from a built
    player, not the Editor, and ship a training config and command-line arguments per scene.
    https://github.com/Balint-H/modular-agents/blob/main/UnityMjExamples/README.md
  - A 2026 paper used ML-Agents 4.0.0 (PPO, Unity side connected over a socket to Python) with the
    plugin in Unity 6.3.3f1. https://arxiv.org/html/2610.26278v1
- A second pattern, Python MuJoCo as the physics and Unity as the picture: a user ran MuJoCo
  separately and streamed joint positions to Unity over ZMQ; the collaborator suggested a script
  on the scene's pre-update event that overwrites `qpos` each tick (offered as untested; the user
  reported it working in the Editor). https://github.com/google-deepmind/mujoco/issues/1637
- The scene's step method (`StepScene`) and the raw model and data pointers are public, so a
  custom bridge is possible in principle.
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/Runtime/Components/MjScene.cs
- Not found: any DeepMind-published example of stepping a plugin scene synchronously from Python;
  any statement of the execution order between the plugin's FixedUpdate and the ML-Agents step.

---

## 5. Platform

- Linux is a documented install target: copy `libmujoco.so.4.2.0` from the release archive, rename
  it `libmujoco.so`, and place it under the project's Assets directory. No system-wide install is
  described. https://mujoco.readthedocs.io/en/stable/unity.html
- The collaborator has "used the plugin on Windows and Linux"; a wrongly named library (version
  suffix left on) produces a `DllNotFoundException`.
  https://github.com/google-deepmind/mujoco/issues/1637
- Built players: the 2026 paper reports compiling for Windows, Linux, macOS and Android (Android
  needed MuJoCo rebuilt from source). https://arxiv.org/html/2610.26278v1
- The collaborator lists "standalone apps for various platforms" as a use.
  https://github.com/google-deepmind/mujoco/discussions/2397
- The documentation does not mention headless operation, batch mode or built players at all.
  https://mujoco.readthedocs.io/en/latest/unity.html
- Authoring (importing MJCF, arranging the scene) is done in the Unity Editor, which is a desktop
  application; see 61-unity-check.md for its Linux requirements. The plugin adds no way to render
  without a display. Inference from the absence above.

---

## 6. Sensors through Unity

### Images

- MuJoCo-driven objects are ordinary GameObjects whose transforms the plugin writes after each
  step, and appearance is handled by Unity meshes and materials, so any Unity camera sees them.
  https://mujoco.readthedocs.io/en/stable/unity.html
- The plugin itself provides no image or depth sensor; an imported MJCF camera is only a Unity
  Camera. https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/Runtime/Importer/MjcfImporter.cs
  Depth in a custom Unity project is a shader the project writes (61-unity-check.md).

### Audio

- The plugin documentation never mentions audio.
  https://mujoco.readthedocs.io/en/latest/unity.html
- The MuJoCo 4.0 announcement and the 4.0 to 4.2 changelog sections do not mention audio either.
  https://github.com/google-deepmind/mujoco/discussions/3773 and
  https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/changelog.rst
- Inference: because MuJoCo bodies are ordinary GameObjects, a Unity AudioSource can sit on one
  and an AudioListener on the robot. The only stated restriction is "at most one MuJoCo component"
  per GameObject. No page shows anyone doing this.
  https://mujoco.readthedocs.io/en/stable/unity.html
- Collision-triggered sound: the plugin has no contact events. The documented way to detect
  contact is a MuJoCo touch sensor whose reading is the normal force.
  https://mujoco.readthedocs.io/en/stable/unity.html Unity's own collision callbacks report
  contacts from Unity's physics engine, not MuJoCo's (search summary of
  https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/physics/contactevent).
  Reading MuJoCo's contact list directly means unsafe C# on the raw data pointer, through
  generated bindings that currently have known struct-layout errors.
  https://github.com/google-deepmind/mujoco/issues/4029
- Microphone count: "Each scene can only have one Audio Listener."
  https://docs.unity.com/en-us/engine/6000.3/manual/audio/reference/class-audio-listener
- Output channels of that one listener follow the speaker mode: 1 (mono), 2 (stereo), 4 (quad),
  5, 6 (5.1) or 8 (7.1). These are loudspeaker feeds for one listening point, not separately
  placed microphones.
  https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/audiospeakermode
- Audio in step with frames instead of real time: `AudioRenderer.Start()` puts the engine in a
  recording mode in which "Unity outputs silence to the audio device and delivers the mixed
  samples through AudioRenderer.Render"; the sample count per call "depends on the frame capture
  rate", and audio rendering moves to the main thread. It captures the main output only.
  https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/audiorenderer
- The ordinary capture hook, `OnAudioFilterRead`, runs on the audio thread about every 20 ms in
  real time.
  https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/monobehaviour/onaudiofilterread
- Steam Audio does not lift the one-listener limit: its Unity listener component "Must be attached
  to a GameObject containing an Audio Listener", and its C API takes a single listener pose in the
  shared simulation inputs. https://valvesoftware.github.io/steam-audio/doc/unity/listener.html
  and https://valvesoftware.github.io/steam-audio/doc/capi/simulation.html
- Asset Store packages advertise blending between up to 4 listeners (search summary of
  https://assetstore.unity.com/packages/tools/audio/multi-audio-listener-237746).
- Inference: several directional microphones would have to be approximated from one listener's
  multichannel mix, or built as custom audio code outside Unity's listener. Neither is offered by
  the plugin or shown in any page read.

---

## 7. Who uses it (2024 to 2026)

- Llobera, Nagorny, Hodossy, Juillard, Charbonnier, "Bringing physics-based controller policies to
  virtual reality", arXiv 2610.26278, submitted 2026-10-19. Physics-based humanoid animation
  trained in MuJoCo MJX, deployed in Unity through "the MuJoCo plugin for Unity3D"; Unity 6.3.3f1,
  ML-Agents 4.0.0. No audio. https://arxiv.org/abs/2610.26278 and
  https://arxiv.org/html/2610.26278v1
- Egle, Kleinbeck, Herzer, Beckerle, Roth, Castellini, "Reliability in Focus: Trust, Agency,
  Ownership, and Gaze Behavior in a VR Prosthesis Simulator", IEEE Transactions on Neural Systems
  and Rehabilitation Engineering vol. 34, 2026. A pasta-box task "implemented in Unity with MuJoCo
  physics simulation". The abstract does not name the plugin. No audio.
  https://elib.dlr.de/224216/
- A Tampere University master's thesis (October 2025): MuJoCo simulation of a hydraulic
  manipulator with a Unity VR teleoperation interface, Unity chosen because of the official plugin
  (search summary; the university site refused automated reading).
  https://trepo.tuni.fi/bitstream/handle/10024/230852/MattilaTuukka.pdf?sequence=2
- Llobera and others, "A Conversational Virtual Agent with Physics-based Interactive Behaviour"
  (2025): a MuJoCo-based character controller on a standalone VR headset (search summary).
  https://www.artanim.ch/pdf/publications/136.pdf
- The collaborator's own description of uses: a development environment for MuJoCo scenes, VR with
  MuJoCo physics, custom interfaces, physics-based animation agents.
  https://github.com/google-deepmind/mujoco/discussions/2397
- Pattern: VR, humanoid character animation and prosthetics. Two of the 2026 paper's authors
  (Balint Hodossy, Joan Llobera) share names with the GitHub accounts (Balint-H, joanllobera)
  that contribute most of the plugin's community code. No legged-robot perception project and no
  project using audio with the plugin was found.

---

## 8. Alternatives: MuJoCo physics with another engine's rendering or audio

- Unreal, URLab (Unreal Robotics Lab): an Unreal Engine 5 plugin embedding MuJoCo; Apache-2.0, 594
  stars, 102 commits, no releases; Unreal 5.7 is "the only tested and supported version"; Windows
  and Linux, dependencies built from source. https://github.com/URLab-Sim/UnrealRoboticsLab and
  https://urlab-sim.github.io/UnrealRoboticsLab/installation/ Announced 2026-04-07 as alpha with
  Linux "experimental". https://jonathanembleyriches.github.io/blog/2026/unrealroboticslab/
  Python client over ZMQ with a `client.step(n_steps=1)` call, documented with the Unreal Editor
  in play mode; needs Python 3.11 or newer. https://urlab-sim.github.io/UnrealRoboticsLab/python/
  Lockstep capture, a headless render server and correct depth planes are roadmap items, not
  shipped. https://urlab-sim.github.io/UnrealRoboticsLab/roadmap/ Runs one simulation at a time.
  No mention of audio anywhere read. https://urlab-sim.github.io/UnrealRoboticsLab/
- Unreal, SPEAR: an example keeps SPEAR's Unreal rendering synchronized to a MuJoCo simulation of
  one exported apartment scene. https://github.com/spear-sim/spear/tree/main/examples/mujoco_interop
  Details in 63-spear-check.md.
- Unreal, official: DeepMind declined an in-house Unreal plugin in 2023 (too large a dependency)
  and pointed to a USD-based bridge that they would not build themselves.
  https://github.com/google-deepmind/mujoco/issues/1094
- Godot: no official binding. Community projects are very small: gstohl/godot-mujoco (MIT, 9
  stars, 66 commits, MuJoCo 4.1.0, Linux built in CI; lights and cameras not drawn; no Python
  control or audio mentioned). https://github.com/gstohl/godot-mujoco Others have 0 to 12 stars.
  https://github.com/search?q=godot+mujoco&type=repositories&s=updated&o=desc
- Blender: blender-mjcf exports a Blender scene to MJCF (MIT, 99 stars). It is an authoring aid,
  not a way to run or render a MuJoCo simulation. https://github.com/Balint-H/blender-mjcf
- NVIDIA Omniverse: Isaac Sim imports MJCF to USD and simulates with PhysX or Newton.
  https://docs.isaacsim.omniverse.nvidia.com/6.2.0/importer_exporter/ext_isaacsim_asset_importer_mjcf.html
  Newton's MuJoCo solver converts the model and "steps it with mujoco_warp" (the GPU port), not
  the C library. https://newton-physics.github.io/newton/1.0.0/integrations/mujoco.html
- MuJoCo's own direction for better pictures is its Filament renderer, shipped in MuJoCo 4.0 with
  physically based materials, image-based lighting and shadows; the old OpenGL viewer is "now in
  maintenance mode". MuJoCo 4.0 also offers an optional OpenUSD importer and exporter.
  https://github.com/google-deepmind/mujoco/discussions/3773
- None of the alternatives read mentions audio.

---

## 9. What the plugin changes about the earlier Unity findings

- Unity license (Personal is for games and entertainment only): unchanged. The plugin is
  Apache-2.0, but it runs inside the Unity Editor and player. Inference; no plugin page discusses
  Unity licensing. https://raw.githubusercontent.com/google-deepmind/mujoco/main/unity/package.json
- Asset Store terms on machine-learning inputs: unchanged; the plugin brings no worlds or assets.
- A built player needs a display to render: unchanged; the plugin documentation says nothing
  about headless use. https://mujoco.readthedocs.io/en/latest/unity.html
- ML-Agents: the plugin makes ML-Agents the expected Python bridge, so its age and Python version
  limit are inherited. https://raw.githubusercontent.com/google-deepmind/mujoco/main/doc/unity.rst
  Added wrinkle: MuJoCo 4.0's Python packages support Python 3.11 to 3.15 and "Python 3.10 is no
  longer supported", so the ML-Agents Python package (Python 3.10 per the earlier check) and the
  MuJoCo 4 Python bindings cannot share one environment.
  https://github.com/google-deepmind/mujoco/discussions/3773
- Stale Unity robotics packages: the plugin replaces the URDF Importer route with direct MJCF
  import, but is itself thinly maintained (section 2).
- Architecture: with the plugin, MuJoCo is stepped from C# inside Unity's fixed-update loop, not
  from Python. Python becomes a remote controller. That is a different design from "MuJoCo 4.2
  driven from Python". https://mujoco.readthedocs.io/en/latest/unity.html

---

## 10. Assessment (inference, not a quoted finding)

- Physics plus Unity pictures: workable on Unity 6000.3, with import gaps and no automated tests
  behind it.
- Audio: the plugin contributes nothing. What it unlocks is plain Unity audio, which has one
  listener per scene, no MuJoCo contact events, and frame-locked capture of the main mix only.
  Several directional microphones are custom work either way.
- Risk: correctness depends on generated bindings that are never compiled in continuous
  integration and had silent data-reading bugs open on the day of reading; the newest Unity
  releases do not compile; maintenance rests on a few volunteers.
- It does not remove any of the Unity obstacles found earlier (license, display, ML-Agents) and it
  moves the physics loop out of Python.

---

## Could not verify

- Whether the plugin works with Unity 6.7 LTS (6000.7). Only 6000.3 (working) and 6000.5/6000.6
  (compile error) were documented in pages read.
- Whether anyone has run the plugin against MuJoCo 4.0, 4.1 or 4.2 native libraries. Only the
  version numbering and documentation file names say 4.2.
- Whether stepping inside Unity is bit-for-bit repeatable across runs, or identical to the same
  model stepped by Python MuJoCo. No test was found.
- The default value of Unity's Fixed Timestep (the Time settings page read does not state it).
- The execution order between the plugin's FixedUpdate and the ML-Agents step, and whether a
  Python `env.step()` maps to exactly one `mj_step`.
- Whether a plugin scene runs physics correctly in a Linux player started with `-batchmode
  -nographics`, or under xvfb on this machine.
- Whether the Unity Editor on Ubuntu 24.04 loads `libmujoco.so` without extra system libraries.
- Whether an AudioSource on a MuJoCo-driven GameObject behaves correctly (position updates,
  Doppler); nobody was found doing it.
- Whether `AudioRenderer` output can be locked to fixed physics ticks (the page ties it to "the
  frame capture rate" without naming the setting), and whether audio is produced at all in a
  player without a graphics device.
- Whether MuJoCo's contact struct is among the nine C# structs with wrong layout.
- Whether Steam Audio's C API can be run with several simulators to get several listeners.
- The Tampere thesis and the Artanim conversational-agent paper: seen only as search summaries
  (trepo.tuni.fi refused automated reading; ieeexplore.ieee.org returned an empty page, so the
  prosthesis paper was read from the DLR record instead).
- Whether the IEEE prosthesis paper uses the official plugin or another MuJoCo binding.
- Whether DeepMind's Proc4Gem work (arXiv 2503.08593) pairs MuJoCo with Unreal rendering; the
  abstract names neither engine. https://arxiv.org/abs/2503.08593
- URLab's bundled MuJoCo version (the README badge says 3.9+, the April 2026 announcement 3.7+),
  whether its `step` call blocks until the step completes, and whether it runs without the
  Unreal Editor.
- Last-commit dates for mj-unity-tutorial, modular-agents, blender-mjcf, URLab and the Godot
  bindings (not shown on the pages read).
- Current state of the older Roboti Unity plugin that the documentation mentions.
- The section of the main MuJoCo changelog older than 3.17.0 was not searched for Unity entries.
