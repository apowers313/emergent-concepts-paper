# Simulated sound for a robot with directional microphones (checked 2026-12-19/20)

Question answered here: MuJoCo has no audio, and the robot will carry a
microphone array (for example the 6-microphone array on the Hiwonder ROSpider)
plus a depth camera. What can supply simulated sound at each microphone --
with level and arrival time depending on where the source is, and ideally on
walls -- as per-tick buffers, from Python, without a display?

Two routes are covered:
- Part A: keep MuJoCo for physics and cameras, and add a sound library that is
  fed the scene geometry and the source and microphone positions each tick.
- Part B: switch to a complete simulator that already has audio.

Every fact below was read from the cited page on 2026-12-19 or 2026-12-20 (the
session ran past midnight). The URL follows the claim. "Search summary" means
the fact came from a search-result excerpt, not from the page itself. Nothing
was installed or run, so no speed, no build, and no "works on this machine"
claim was tested. Statements marked "Inference" are this note's reasoning, not
something a page said.

Target machine used for the "conflicts" lines: Ubuntu 24.04, one RTX 4070
SUPER 12 GB, NVIDIA driver 580, Python 3.10-3.12 with uv, no root, no Docker,
no Conda, no ROS.

Reference points:
- The current MuJoCo release is 4.2.0, dated December 16, 2026; the words
  audio, sound, microphone and acoustic do not appear in the changelog from
  4.2.0 back to partway through 4.0.0 (the part of the page that was read).
  https://mujoco.readthedocs.io/en/stable/changelog.html
- NVIDIA staff on Isaac Sim, Oct 6, 2025: "Isaac Sim currently does not
  provide native support for audio simulation or microphone arrays."
  https://forums.developer.nvidia.com/t/simulate-microphone-array/323850

## 1. Short answer

- No simulator found gives all of: several microphone channels, echoes and
  occlusion from scene geometry, collision sounds, synchronous stepping from
  Python, no display, and current maintenance. Each one misses at least two.
- The best fit is to keep MuJoCo and add pyroomacoustics. It is MIT licensed,
  installs with pip, had a release on 2026-12-11, takes microphone arrays with
  per-microphone directional patterns, and since that release builds rooms
  from triangle meshes. It has no notion of a moving source, so the impulse
  responses must be recomputed as things move, and it does not model
  diffraction (sound bending around an edge).
- Steam Audio (Valve, Apache-2.0, release 4.8.1 in February 2026) is the
  maintained option with real occlusion, transmission through walls and
  rigid moving geometry, and it processes caller-supplied buffers frame by
  frame. It is a C library with no Python bindings found, it is built around
  one listener with head-related (binaural) or Ambisonic output and not a
  microphone array, and its direct-path output has no arrival-time delay.
- The most physically complete option, Meta's ray tracer used by SoundSpaces
  2.0 and the Habitat-Sim audio sensor, is three archived repositories deep,
  is distributed as non-commercial binaries, and needs a source build of
  Habitat-Sim.
- Collision sounds are a separate problem from propagation. MuJoCo reports
  contacts and contact forces each step; turning one into a waveform needs
  either a synthesizer (Clatter, a command-line tool from the ThreeDWorld
  team, is the only one found that ships a Linux binary and needs neither a
  game engine nor a trained model) or recorded samples.

## 2. Part A -- libraries that could add sound to a MuJoCo scene

### 2.1 pyroomacoustics

- Latest version 0.11.0, released Dec 11, 2026; MIT; "Python >=3.10", with
  classifiers for Python 3.10 through 3.15; install with
  `pip install pyroomacoustics`. https://pypi.org/project/pyroomacoustics/
  (The project changelog dates 0.11.0 as 2026-12-12.)
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
- What it computes: a "hybrid room impulse response (RIR) generator combining
  the image source model (ISM) and ray tracing"; the core is C++.
  https://pypi.org/project/pyroomacoustics/
- The image source model is the default and "considers the walls as perfect
  reflectors"; the hybrid of image sources (early echoes) plus ray tracing
  (diffuse tail, wall scattering) is called "an experimental hybrid simulator"
  that "has not been thoroughly tested yet and should be used with care".
  https://pyroomacoustics.readthedocs.io/en/pypi-release/pyroomacoustics.room.html
- Geometry: box rooms (ShoeBox), 2-D polygons extruded to 3-D, and, new in
  0.11.0, `Room.from_mesh`, which builds 3-D rooms from triangle meshes.
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
  `from_mesh` takes a vertex array and a triangle index array, with faces
  "ordered counter-clockwise when viewed from outside the room", and one
  material for all faces or one per face. Whether the mesh must be closed is
  not stated. https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.room.html
- Occlusion: 0.11.0 added a bounding-volume hierarchy used for 3-D ray
  tracing, shadow rays, and image-source obstruction checks.
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
  The docs say mesh rooms use it "for fast ray tracing and occlusion
  queries". https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.room.html
- Diffraction: not mentioned on the docs page or in the changelog entries
  read. https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.room.html
- Microphone arrays: microphone positions are one array "of size (ndim,
  nmics)"; a list of directivity objects can be passed, one per microphone.
  https://pyroomacoustics.readthedocs.io/en/pypi-release/pyroomacoustics.room.html
- Directional patterns: the cardioid family (figure-eight, hypercardioid,
  cardioid, subcardioid), and since 0.8.0 measured patterns loaded from SOFA
  files, plus a 3-D rotation class for orienting sources and receivers.
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
- A warning on the docs page says directivity "is only supported for the
  image source method (ISM)" and, for sources, only for box rooms. That
  warning is dated "As of Sep 6, 2021".
  https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.room.html
  The changelog for 0.10.0 (2026-04-01) adds source directivities for
  non-box rooms through the image source model and a `sample_rays` method on
  directivities for ray tracing, so the warning looks partly out of date.
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
- Output: `compute_rir()` computes "the room impulse response between every
  source and microphone", stored so that "the outer list is on microphones
  and the inner list over sources". The fractional-delay filter adds a fixed
  global delay to every impulse response.
  https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.room.html
- Free-field only: `AnechoicRoom` sets the image order to zero, which is
  direct path only.
  https://pyroomacoustics.readthedocs.io/en/pypi-release/pyroomacoustics.room.html
- Moving sources or microphones: not mentioned anywhere on the docs page or
  in the changelog; positions are fixed when added.
  https://pyroomacoustics.readthedocs.io/en/pypi-release/pyroomacoustics.room.html
- Real time: it is an offline calculation with no sound-card dependency
  (nothing on the pages ties it to an audio device). Multi-threaded ray
  tracing respects a thread-count setting.
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
- Conflicts with the machine: none found on paper (pip wheels, CPU only).

### 2.2 Steam Audio (Valve)

- License Apache-2.0; latest release v4.8.1, published 2026-02-11; earlier
  releases 4.8.0 (2025-11-26), 4.7.0 (2025-08-11), 4.6.1 (2025-04-11).
  https://github.com/ValveSoftware/steam-audio
  https://api.github.com/repos/ValveSoftware/steam-audio/releases?per_page=5
- Release files are zips: steamaudio_4.8.1.zip (the library) plus Unity,
  Unreal, FMOD and Wwise plugins.
  https://api.github.com/repos/ValveSoftware/steam-audio/releases?per_page=5
- Platforms: "Windows (32 bit and 64 bit), Linux (32 bit and 64 bit), macOS",
  also Android and iOS. https://github.com/ValveSoftware/steam-audio
- Direct path: distance attenuation, air absorption (3-band), source
  directivity (a weighted dipole, or a caller-supplied pattern), occlusion as
  "a fraction value between 0 and 1", and transmission through the occluder
  (3-band). https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Echoes: "Steam Audio can simulate how sound from a source is reflected off
  of surrounding geometry" by ray tracing, with ray count, bounce count and
  duration configurable; the result is an Ambisonic impulse response.
  https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Sound around corners ("pathing"): finds "the shortest paths from a source
  to the listener that travel from one probe to another, without being
  occluded"; the probe data is baked ahead of time and assumes static
  geometry. https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Geometry: static triangle meshes with materials, and instanced meshes that
  can move as rigid bodies ("Instanced meshes cannot deform in any way; they
  can only undergo rigid-body motion").
  https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Ray tracers: a built-in one on all platforms; Embree on Windows, Linux and
  macOS; Radeon Rays (GPU) on 64-bit Windows only; or caller callbacks.
  https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Not tied to a sound card: effects take an input buffer and an output
  buffer of a caller-chosen frame size; the guide does not mention audio
  device input or output.
  https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Listener model: the shared simulation inputs hold a single `listener`
  ("The position and orientation of the listener"). The guide does not
  mention multiple listeners, microphone arrays or microphone directivity.
  https://valvesoftware.github.io/steam-audio/doc/capi/simulation.html
  https://valvesoftware.github.io/steam-audio/doc/capi/guide.html
- Arrival time: the direct-effect parameters are attenuation, air
  absorption, directivity, occlusion and transmission; there is no delay or
  time-of-flight field.
  https://valvesoftware.github.io/steam-audio/doc/capi/direct-effect.html
- Python: no Python binding was found. Bindings found are Rust (audionimbus),
  .NET (SteamAudio.NET) and Java. (search summary)
  https://docs.rs/crate/audionimbus https://www.github.com/Mirsario/SteamAudio.NET
  https://pypi.org/pypi/steamaudio/json returns 404 (no package by that name).
- Inference: using it from Python means writing a ctypes or cffi wrapper
  around the C library, and running one simulation pass per microphone or
  decoding an Ambisonic field to microphone positions. For a small array,
  the differences in arrival time between microphones would have to be added
  by hand, because the direct path carries no delay.
- Conflicts with the machine: none found on paper if the release zip holds
  Linux binaries (the zip was not opened).

### 2.3 gpuRIR

- "Room Impulse Response (RIR) simulation using the Image Source Method (ISM)
  with GPU acceleration"; a `Tdiff` setting switches to a diffuse
  reverberation model after a chosen time.
  https://github.com/DavidDiazGuerra/gpuRIR
- Geometry: a room is three dimensions plus six wall reflection
  coefficients, so box rooms only; no mesh input, hence no occlusion.
  https://github.com/DavidDiazGuerra/gpuRIR
- Directional patterns for sources and receivers: omni, half-omni, cardioid,
  hypercardioid, subcardioid, bidirectional, each with an orientation vector.
  https://github.com/DavidDiazGuerra/gpuRIR
- Motion: `simulateTrajectory` filters "an audio signal by the RIRs of a
  motion trajectory recorded with a microphone array".
  https://github.com/DavidDiazGuerra/gpuRIR
- Install: pip from the GitHub zip, not from PyPI; needs the NVIDIA CUDA
  Toolkit, a C++11 compiler and CMake 3.23 or later.
  https://github.com/DavidDiazGuerra/gpuRIR
- Speed claim: about 100 times faster than CPU implementations (the
  project's own statement). https://github.com/DavidDiazGuerra/gpuRIR
- License AGPL-3.0; last push 2026-08-25; not archived; no tagged releases.
  https://api.github.com/repos/DavidDiazGuerra/gpuRIR
- Conflicts with the machine: needs a CUDA Toolkit and a compiler already
  present; whether they are was not checked.

### 2.4 Meta RLR-Audio-Propagation (the SoundSpaces 2.0 renderer)

- "This project hosts the binaries and headers for the audio propagation
  engine used in sound-spaces"; platform "Linux - x64"; license CC-BY-NC;
  "This repository was archived by the owner on Oct 31, 2023."
  https://github.com/facebookresearch/rlr-audio-propagation
- It is reached through the Habitat-Sim audio sensor, described as a
  "bi-directional ray tracer based audio simulator" whose output "is an
  impulse response for the listener". Diffraction is on by default,
  transmission is optional, per-surface audio materials are supported.
  https://github.com/facebookresearch/habitat-sim/blob/main/docs/AUDIO.md
- Output layouts: mono, stereo, binaural (default), quad, 5.1, 7.1 and
  Ambisonics. Custom microphone arrays are not described.
  https://github.com/facebookresearch/habitat-sim/blob/main/docs/AUDIO.md
- SoundSpaces 2.0 describes itself as rendering "arbitrary sounds captured
  from arbitrary microphone locations" from "a 3D mesh of a real-world
  environment", with "on-the-fly geometry-based audio rendering".
  https://arxiv.org/abs/2206.08312
- The SoundSpaces repository is archived: "archived by the owner on Nov 1,
  2024"; code license CC-BY-4.0.
  https://github.com/facebookresearch/sound-spaces
- No standalone Python package: the engine is built into Habitat-Sim with
  `HABITAT_WITH_AUDIO=ON pip install . --no-build-isolation`, and "Audio
  sensor is only available on Linux".
  https://github.com/facebookresearch/habitat-sim/blob/main/BUILD_FROM_SOURCE.md
- Conflicts with the machine: see Habitat-Sim in section 3.1. Also the
  non-commercial license.

### 2.5 pygsound and GSound-SIR

- pygsound is "the Python package that wraps GSound's codebase for
  efficiently computing room impulse responses" with specular and diffuse
  reflections. Geometry can be "a `.obj` file with an optional `.mtl` file",
  or a box. "This repo's python API has not exposed all of GSound's
  components." Diffraction and moving sources are not mentioned.
  https://github.com/GAMMA-UMD/pygsound
- PyPI version 0.3, uploaded 2022-02-03, with Linux wheels for Python 3.6 to
  3.10 only. https://pypi.org/pypi/pygsound/json
- Last push 2023-01-17; license reported as "Other"; not archived.
  https://api.github.com/repos/GAMMA-UMD/pygsound
- GSound-SIR is "a Python-based extension of GSound" that can "Synthesize
  spatial impulse responses up to 9th-order Ambisonics" and exposes per-ray
  arrival times, directions and energy. It is built from source inside a
  Conda environment with Python 3.10; an update dated 12/19/2025 added NVIDIA
  OptiX support. Bindings are Apache-2.0; core GSound has its own license.
  https://github.com/yongyizang/GSound-SIR
- Conflicts with the machine: pygsound wheels stop at Python 3.10 and need
  the FFTW system library; GSound-SIR documents a Conda build.
  https://github.com/GAMMA-UMD/pygsound https://github.com/yongyizang/GSound-SIR

### 2.6 isaac-audio-sensors (community)

- "An open-source robot-audition SDK for Python, Isaac Sim, Isaac Lab, and
  NVIDIA Kit." It models microphone arrays with "explicit geometry, pose,
  sample rate, directivity, gain, and signal effects".
  https://github.com/PatrizioAcquadro/isaac-audio-sensors
- Works without Isaac: "The Python core imports without them", and the
  quickstart "uses the Python core and needs neither Isaac nor a GPU".
  https://github.com/PatrizioAcquadro/isaac-audio-sensors
- Sound models: analytic direct path in the core; room acoustics through an
  optional extra that depends on pyroomacoustics (>=0.10.1,<0.11); and an
  optional geometry model built from USD scenes with direct/transmission,
  specular, selected-route non-line-of-sight and diffuse parts.
  https://pypi.org/pypi/isaac-audio-sensors/json
- Its own stated limits: "Geometry's selected-route diffraction is
  uncalibrated, and full-room moving equivalence is not established."
  https://github.com/PatrizioAcquadro/isaac-audio-sensors
- Version 3.0.0 uploaded 2026-10-22 (2.0.0 on 2026-08-21); Apache-2.0;
  Python >=3.10. https://pypi.org/pypi/isaac-audio-sensors/json
- Maturity: 2 stars, 0 forks, one maintainer.
  https://github.com/PatrizioAcquadro/isaac-audio-sensors
- MuJoCo is not mentioned. https://github.com/PatrizioAcquadro/isaac-audio-sensors

### 2.7 Google Resonance Audio

- "This repository was archived by the owner on Nov 11, 2023. It is now
  read-only." License Apache-2.0. Source of the C++ library plus Unity, FMOD,
  Wwise and DAW integrations. No Python binding is mentioned.
  https://github.com/resonance-audio/resonance-audio
- Room model as used in ThreeDWorld: "Resonance Audio creates a "reverb
  space" is a box-shaped volume", with a material per surface -- a box-room
  reverb, not echoes traced from the scene mesh.
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/audio/resonance_audio.md
- The Unity plugin can "estimate reverberation from game geometry".
  https://github.com/resonance-audio/resonance-audio

### 2.8 Microsoft Project Acoustics

- The customer repository "was archived by the owner on Jul 1, 2024. It is
  now read-only." The last release named is "Version 2022.1 - November 2022".
  It shipped as Unity and Unreal (with Wwise) plugins.
  https://github.com/microsoft/ProjectAcoustics
- A Unity forum post of June 26, 2024 says "Project Acoustics is being
  discontinued". No official Microsoft statement is quoted there.
  https://discussions.unity.com/t/project-acoustics-discontinued/368686
- The Microsoft documentation address for Project Acoustics now lands on a
  generic Xbox documentation hub, with no Project Acoustics content.
  https://learn.microsoft.com/en-us/gaming/acoustics/what-is-acoustics
- No Python interface was found on any of these pages.

### 2.9 NVIDIA Omniverse and Isaac audio

- Omniverse USD audio has sound prims that are "spatial" or "non-spatial"
  and a listener. Per sound: distance attenuation (inverse, linear,
  linear-square), cone angles with volume and low-pass, optional Doppler,
  and optional "Enable Distance Delay" based on the speed of sound (default
  340 m/s; stage default off).
  https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_audio.html
- One listener is active at a time: "By default, the active camera will be
  the listener", or a chosen listener prim.
  https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_audio.html
- Output is a speaker layout (mono up to 9.1.6) sent to an audio device. The
  page does not mention reverb, occlusion or any effect of scene geometry.
  https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_audio.html
- The stage audio interface has capture "streamers" that write to a file or
  an event stream, plus setters for the speed of sound, Doppler and the
  active listener. No method for faster-than-real-time rendering and no
  geometry, occlusion or reflection terms appear.
  https://docs.omniverse.nvidia.com/kit/docs/omni.usd/1.20.1/omni.usd.audio/omni.usd.audio.IStageAudio.html
- NVIDIA staff in 2021 called the wav dump "only meant as a debugging tool
  really" and said movie capture did not include audio.
  https://forums.developer.nvidia.com/t/export-audio/180951
- Isaac Sim 6.0 (announced Jun 8, 2026): "Isaac Sim now supports acoustic
  sensors", which simulate ultrasonic wave propagation; audio and
  microphones are not mentioned.
  https://github.com/isaac-sim/IsaacSim/discussions/655
- That sensor, RTX Acoustic (formerly "Ultrasonic"), is active: transducers
  transmit and receive, the example is a 40,000 Hz center frequency, and the
  output is amplitude samples per transmitter-receiver pair. It is not a
  microphone that hears scene sounds.
  https://docs.isaacsim.omniverse.nvidia.com/latest/sensors/isaacsim_sensors_rtx_acoustic.html

### 2.10 Treble (commercial)

- Treble announced (article dated December 11, 2026) an integration with
  NVIDIA Isaac Sim to simulate what a robot's microphones would capture as
  it moves, to be shown at CES on January 6-9, 2027. The platform is called
  "cloud-based". Availability, price and license are not stated.
  https://audioxpress.com/news/treble-showcases-acoustic-intelligence-platform-for-robots-and-physical-ai-at-ces-2027

### 2.11 Projects from 2025-2026 that pair MuJoCo with sound

- Sound2Place (labeled AAAI 2027): learns placement "in MuJoCo from contact
  audio rewards". The audio comes from ReCAudio, a learned generator
  "adapted from MMAudio" that turns a collision description into a wav file.
  Not spatial. Code MIT, but "Pretrained weights, datasets, 3D simulation
  assets, and hardware calibration poses are not included", and the base
  MMAudio weights are CC BY-NC 4.0. https://github.com/Sound2Place/Sound2Place-Code
- "The Sound of Simulation" (MultiGen, July 2025, revised September 2025):
  "integrates large-scale generative models into traditional physics
  simulators" and synthesizes audio "conditioned on simulation video". No
  code link on the abstract page. https://arxiv.org/abs/2507.02864
- onda-labs-robot-hearing: a search excerpt describes an audio perception
  SDK "Integrated with NVIDIA Isaac Sim and MuJoCo" with a configurable
  microphone array. The repository page and its API record both returned 404
  today, so nothing about it could be confirmed.
  https://github.com/malessandro-ui/onda-labs-robot-hearing
- "Play it by Ear" (2022) used MuJoCo and approximated sound "using the
  average external force on the object". (search summary)
  https://arxiv.org/pdf/2205.14850
- No project was found that renders spatial microphone-array audio from a
  MuJoCo scene with pyroomacoustics, Steam Audio or gpuRIR (one search).

### 2.12 How a collision in the simulator becomes a sound

What MuJoCo provides:
- After a step, the collision stage "records them in the array
  `mjData.contact`", and "mj_contactForce can be used to convert the force
  generated by a given contact into a more intuitive format: a 3D force
  followed by a 3D torque".
  https://mujoco.readthedocs.io/en/stable/programming/simulation.html

Synthesizers and data:
- Clatter (ThreeDWorld team): "a C# library that can synthesize plausible
  sounds from physics-driven events", "impact and scrape sounds"; inputs are
  "the mass of the two objects, their 'audio materials', the relative
  velocity, and so on"; rolling is planned but not implemented; alpha
  ("likely still buggy and unstable"). License: Hippocratic License HL3 (an
  ethical-use license, not a standard open-source one).
  https://github.com/alters-mit/clatter
- Clatter has a command-line program with prebuilt Linux, macOS and Windows
  binaries (version 0.1.4). Arguments include the two materials, masses,
  amplitudes, resonances, speed and type (impact or scrape). Without an
  output path it writes raw audio to standard output so other programs can
  call it; the page shows a Python example. Sample rate and seeding are not
  stated. https://alters-mit.github.io/clatter/cli_overview.html
- PyImpact (the Python predecessor inside ThreeDWorld): "PyImpact has been
  deprecated" in favor of Clatter. It builds the audio on the Python side
  from per-object mass, bounciness, amplitude, resonance, size and material
  plus per-frame collision data, then sends it to the Unity build to play.
  Scrapes are partial; "Rolls aren't implemented yet."
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/py_impact/py_impact.md
- ObjectFolder 2.0 (CVPR 2022): "a dataset of 1,000 objects in the form of
  implicit representations"; the audio network yields "impact sounds of the
  object at each position of specified force profile". A script takes
  contact points (N by 3) and force vectors (N by 3) and writes wav files.
  Setup uses Conda; stated prerequisites are Ubuntu 20.04 and an NVIDIA GPU.
  License CC BY 4.0. It covers only its own 1,000 objects.
  https://github.com/rhgao/ObjectFolder
- RealImpact (CVPR 2023): 150,000 recordings of impact sounds from 50
  household objects, with impact and microphone locations and force
  profiles. It is recordings, not a synthesizer. (search summary)
  https://arxiv.org/abs/2306.09944v1
- DiffImpact (CoRL 2021): code and two notebooks (analysis by synthesis,
  source separation); Conda environment plus a DDSP fork; MIT. The page does
  not say it can synthesize sound for a new simulated collision.
  https://github.com/samuel-clarke/diffimpact
- Sonicverse does not list collision sounds; "collision signal" is a robot
  input only. https://github.com/StanfordVL/sonicverse
- Inference: the simplest route is recorded or synthesized clips triggered
  by a new MuJoCo contact and scaled by the contact force or the relative
  speed, then passed through the propagation library like any other source.
  Clatter's command-line program fits this without a game engine.

### 2.13 How the pieces would fit a tick loop (inference, not from a page)

- None of the libraries above delivers "one buffer per microphone per tick"
  directly. pyroomacoustics and gpuRIR return impulse responses for fixed
  positions; the caller convolves each source signal with them.
- A tick loop would therefore: read source and microphone positions from
  MuJoCo; compute or update the impulse responses; convolve the next block
  of each source's signal, carrying the convolution tail into the next tick;
  and sum per microphone. Cross-fading between successive impulse responses
  is needed to avoid clicks when things move.
- Reproducibility then depends on fixed seeds for ray tracing (pyroomacoustics
  0.10.0 added a package-wide random number generator) and on nothing
  reading the wall clock.
  https://raw.githubusercontent.com/LCAV/pyroomacoustics/master/CHANGELOG.rst
- A direct-path-only model (delay = distance / speed of sound, level falling
  with distance, a directional gain per microphone) needs no library and is
  exactly reproducible; it gives direction and distance but no walls.

## 3. Part B -- complete simulators that already include audio

### 3.1 Habitat-Sim audio sensor (SoundSpaces 2.0), and SonicSim

- Status: "This repository was archived by the owner on Oct 26, 2026" and is
  read-only. The README warns: "Beyond v0.3.4 this project is no longer
  receiving official active development or maintenance by Meta internal
  teams." License MIT. Newest tag v0.3.4.
  https://github.com/facebookresearch/habitat-sim
  https://api.github.com/repos/facebookresearch/habitat-sim/tags?per_page=3
- What the archive means for audio: the audio sensor code and its build
  switch are still in the archived repository, but it sits on a binary
  engine archived on Oct 31, 2023, and the SoundSpaces layer above it was
  archived on Nov 1, 2024. No layer will receive fixes.
  https://github.com/facebookresearch/habitat-sim/blob/main/BUILD_FROM_SOURCE.md
  https://github.com/facebookresearch/rlr-audio-propagation
  https://github.com/facebookresearch/sound-spaces
- Spatial audio at the agent: yes, as an impulse response per render, read
  with `sim.get_sensor_observations()["audio_sensor"]`; sample rate default
  44100. https://github.com/facebookresearch/habitat-sim/blob/main/docs/AUDIO.md
- Channels: mono, stereo, binaural (2), quad (4), 5.1 (6), 7.1 (8), or
  Ambisonics. A custom array is not described.
  https://github.com/facebookresearch/habitat-sim/blob/main/docs/AUDIO.md
- Echoes from scene geometry: yes, ray traced, with diffraction, optional
  transmission and materials.
  https://github.com/facebookresearch/habitat-sim/blob/main/docs/AUDIO.md
- Sources: one source position is set per call
  (`setAudioSourceTransform`); multiple simultaneous sources and collision
  sounds are not described.
  https://github.com/facebookresearch/habitat-sim/blob/main/docs/AUDIO.md
- Stepping without a display: a headless build is documented for "systems
  without an attached display".
  https://github.com/facebookresearch/habitat-sim/blob/main/BUILD_FROM_SOURCE.md
- Install: Conda is the recommended route; pip compiles from source; audio
  needs `HABITAT_WITH_AUDIO=ON` and is Linux only. The listed system
  packages are installed with `sudo apt-get install`.
  https://github.com/facebookresearch/habitat-sim
  https://github.com/facebookresearch/habitat-sim/blob/main/BUILD_FROM_SOURCE.md
- The SoundSpaces 2.0 guide still describes the older route: Conda with
  Python 3.9, a special Habitat-Sim branch built with `--headless --audio`,
  Habitat-Lab v0.2.2 with a one-line patch, and GLIBC 2.29 or newer.
  https://github.com/facebookresearch/sound-spaces/blob/main/INSTALLATION.md
- SonicSim (ICLR 2025), "developed based on the embodied AI simulation
  platform, Habitat-sim", adds moving sources and microphone layouts
  "including mono, binaural, and Ambisonics, along with support for custom
  linear and circular microphone arrays". Conda with Python 3.10 or a Docker
  image; CC-BY-SA-4.0. It is a dataset generator, not a robot simulator.
  https://github.com/JusperLee/SonicSim
- Conflicts with the machine: source build with system packages that the
  docs install with sudo; Conda-centered instructions; non-commercial
  binary audio engine; archived.

### 3.2 ThreeDWorld (TDW)

- Audio is "handled internally by the Unity physics engine". It is "strictly
  in realtime": "It isn't possible for the underlying Unity engine to process
  audio at a faster rate." And "it isn't possible to directly capture audio
  data from the build" -- "It must be recorded with an external program."
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/audio/overview.md
- Recording uses a wrapper around the external program fmedia, capturing the
  system sound device ("Stereo Mix" on Windows and Linux); "The controller
  and build must be on the same computer."
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/audio/record_audio.md
- So audio does not come back to Python per step. The docs advise setting
  the target frame rate to 60 so that "the audio rate will match the physics
  and render rate"; a Linux server needs pulseaudio, socat and alsa-utils.
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/audio/initialize_audio.md
- Channels: one audio sensor on one avatar in every example; no maximum is
  stated. https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/audio/initialize_audio.md
- Echoes: Unity's built-in audio, or Resonance Audio with a box-shaped
  reverb space and occlusion ("a wall between the audio source and the
  listener will affect the output").
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/audio/resonance_audio.md
- Collisions produce sound: yes, this is its strong point. Clatter "can
  synthesize plausible sounds from physics-driven events" from masses,
  audio materials and relative velocity; "Clatter is an upgrade and
  replacement of PyImpact."
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/clatter/overview.md
- Maintenance: last release v1.13.0, published 2024-05-31.
  https://api.github.com/repos/threedworld-mit/tdw/releases?per_page=3
  The project describes itself as in long-term support (see
  61-unity-check.md in this folder).
- Display: the build "is a windowed application that requires a display and
  a GPU".
  https://github.com/threedworld-mit/tdw/blob/master/Documentation/lessons/setup/install.md
- Conflicts with the machine: needs a display server (its server guide says
  starting one needs sudo; see 61-unity-check.md), a system sound device to
  record from, real-time pacing, and no per-step audio in Python.

### 3.3 NVIDIA Isaac Sim 6.x

- No native microphone or audio sensor (staff statement, Oct 6, 2025).
  https://forums.developer.nvidia.com/t/simulate-microphone-array/323850
- The 6.0 "acoustic sensors" are ultrasonic transmit-receive sensors.
  https://docs.isaacsim.omniverse.nvidia.com/latest/sensors/isaacsim_sensors_rtx_acoustic.html
- The underlying Omniverse audio gives one active listener, distance
  attenuation, cones, optional Doppler and distance delay, and speaker-layout
  output to a device; no geometry effects are documented (section 2.9).
  https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_audio.html
- Add-ons: the community isaac-audio-sensors package (section 2.6) and the
  announced commercial Treble integration (section 2.10).
- Conflicts with the machine: Isaac Sim's published minimum is a 16 GB GPU
  and a newer tested driver (see 60-isaac-check.md in this folder).

### 3.4 Unity (with or without the Steam Audio plugin or the MuJoCo plugin)

- The Audio Listener "acts as a microphone-like device", and "Each scene can
  only have 1 Audio Listener to work properly." (Unity 6000.7 manual)
  https://docs.unity.com/en-us/engine/current/manual/audio/reference/class-audio-listener
- Offline capture: `AudioRenderer` "Records the main audio output of the
  application." While recording, "Unity outputs silence to the audio device
  and delivers the mixed samples through AudioRenderer.Render instead";
  Render is called once per frame and the sample count "depends on the frame
  capture rate". So audio can be pulled per frame, paced by frames and not
  by the sound card -- but it is the single listener's mix.
  https://docs.unity.com/en-us/engine/current/script-reference/unityengine/audiorenderer
- A script hook, `OnAudioFilterRead(float[] data, int channels)`, receives
  interleaved audio chunks on the audio thread, "every ~20ms depending on
  the sample rate and platform".
  https://docs.unity.com/en-us/engine/current/script-reference/unityengine/monobehaviour/onaudiofilterread
- The Steam Audio Unity plugin adds binaural rendering, "raycast occlusion
  to check if the source is occluded from the listener by any geometry",
  transmission, and "real-time ray tracing to model how sound is reflected
  by geometry". Geometry must be tagged and exported; moving objects must
  "move/animate as a rigid body".
  https://valvesoftware.github.io/steam-audio/doc/unity/guide.html
- Collision sounds: nothing built in was found; it would be a script that
  plays a clip on a collision event (not checked against a page).
- MuJoCo physics inside Unity: "The MuJoCo Unity plug-in allows the Unity
  Editor and runtime to use the MuJoCo physics engine"; "our plug-in relies
  on Unity to step the simulation". It has no Python interface of its own
  (the page suggests Unity's ML-Agents for talking to an external process),
  and "does not support loading MJCF scenes that use MuJoCo plugins".
  Install steps reference MuJoCo 4.2.0.
  https://mujoco.readthedocs.io/en/stable/unity.html
- Inference: six microphone channels are not available from stock Unity,
  because there is one listener and its output is a speaker or binaural mix.
  A six-channel array would need custom per-microphone processing inside
  Unity, at which point the propagation math is being written by hand anyway.
- Conflicts with the machine: the editor needs a desktop session and a
  sign-in, and a built player needs an X display to render images (see
  61-unity-check.md in this folder).

### 3.5 Unreal Engine and SPEAR

- SPEAR's README does not mention audio, sound or microphones; its sensor is
  a camera. It does expose "over 14K unique UE functions to Python", so
  engine audio functions may be reachable, but the page does not say so.
  https://github.com/isl-org/spear/blob/main/README.md
- Offline audio in Unreal goes through the Movie Render Queue, which an Epic
  engineer described (Feb 10, 2026) as "just a non-real-time render of the
  audio engine". The same thread reports that spatialized sound is missing
  or flattened in those renders in UE 5.4 through 5.7, with Epic saying
  "we're looking into it" and no fix posted as of Aug 19, 2026.
  https://forums.unrealengine.com/t/movie-render-queue-does-not-capture-spatial-audio/2706081
- Steam Audio ships an Unreal plugin (4.27 and later).
  https://github.com/ValveSoftware/steam-audio
- Conflicts with the machine: large engine download behind an Epic account
  and a multi-step source build for SPEAR (see 63-spear-check.md).

### 3.6 Sonicverse and iGibson

- Sonicverse is "a multisensory simulation platform with integrated
  audio-visual simulation", "Built upon iGibson and Resonance audio",
  claiming "realistic continuous audio rendering in 3D environments in
  real-time" at a "rendering frame rate of 10 Hz and an audio sampling rate
  of 48,000 Hz". Resonance Audio must be built from source with an iGibson
  plugin target. MIT. https://github.com/StanfordVL/sonicverse
- Last push 2023-03-18; not archived. https://api.github.com/repos/StanfordVL/sonicverse
- iGibson itself: last push 2024-06-26; not archived; MIT.
  https://api.github.com/repos/StanfordVL/iGibson
- Channel count, and whether collisions make sound, are not stated on the
  Sonicverse page. https://github.com/StanfordVL/sonicverse
- No audio in OmniGibson or BEHAVIOR-1K was found (search summary; the
  Sonicverse page says on 2/13/2023 "We are integrating the audio simulation
  part to the latest OmniGibson", with nothing later).
  https://github.com/StanfordVL/sonicverse

### 3.7 Webots

- Latest stable release R2027a, published 2026-12-03.
  https://api.github.com/repos/cyberbotics/webots/releases/latest
- It has a Speaker node: "a loudspeaker device that can be embedded onboard
  a robot or standing in the environment", "used to play sounds and perform
  text-to-speech from the controller API".
  https://raw.githubusercontent.com/cyberbotics/webots/released/docs/reference/speaker.md
- The reference manual's node list has Speaker but no Microphone entry, so
  there is no documented device that lets a robot hear.
  https://raw.githubusercontent.com/cyberbotics/webots/released/docs/reference/menu.md

### 3.8 Gazebo

- The logical audio sensor plugin "allows for the usage of logical audio
  sources and microphones in a simulation environment", but it "does not
  play actual audio to a device like speakers" and produces no waveform. A
  microphone publishes a detection message naming the source and a volume
  from 0.0 to 1.0, computed from distance attenuation settings. Walls and
  occlusion are not mentioned.
  https://gazebosim.org/api/sim/9/logicalaudiosensor.html

### 3.9 AI2-THOR

- No audio feature is documented. The issue tracker shows a feature request
  "Any way to add sound?" (#19, Jan 16, 2018) and a merged change titled
  "disabling unity audio" (#475, Sep 23, 2020).
  https://github.com/allenai/ai2thor/issues?q=audio
- Third parties have added Resonance Audio to AI2-THOR for audio-visual
  navigation ("Look, Listen, and Act"). (search summary)
  https://arxiv.org/pdf/1912.11684

### 3.10 Genesis

- The sensor families documented are inertial, contact and force, tactile,
  raycaster (lidar, depth camera), camera, surface distance and temperature
  grid. No audio, microphone or sound sensor is listed.
  https://genesis-world.readthedocs.io/en/latest/user_guide/sensing/index.html

### 3.11 Others found

- Habitat-Echo (paper submitted 29 Jan 2026, revised 27 Sep 2026): "integrates
  sound rendering with physical interaction". It uses "precomputed Room
  Impulse Responses (RIRs) in SoundSpaces", convolved on the fly, output as
  binaural audio, with several sources mixed; sounds are recorded clips
  mapped to object categories. "code and datasets will be released upon
  acceptance". https://arxiv.org/abs/2601.21667 https://arxiv.org/html/2601.21667v2
- HEAR-Bench (March 2026, revised September 2026): "the first sound-centric
  manipulation benchmark with strict causal timing rules"; code at
  https://hear.irmv.top . https://arxiv.org/abs/2603.16086
  A search excerpt says it is built on RoboTwin2 and includes dropping a
  cube to produce an impact sound. (search summary)
  https://arxiv.org/html/2603.16086

## 4. Ranked shortlists

### 4.1 Add audio to MuJoCo

| Rank | Option | Walls | Microphone array | Moving things | Python | License | Last release | Main catch |
|---|---|---|---|---|---|---|---|---|
| 1 | pyroomacoustics 0.11.0 | Echoes by image sources and ray tracing; triangle meshes with obstruction checks; no diffraction | Yes, with a directional pattern per microphone | Not modeled; recompute per tick | pip | MIT | 2026-12-11 | Mesh rooms are one week old; hybrid simulator flagged experimental |
| 2 | Steam Audio 4.8.1 | Occlusion, transmission, ray-traced echoes, baked paths around corners; rigid moving geometry | No: one listener, binaural or Ambisonic output | Yes | None found; C library | Apache-2.0 | 2026-02-11 | Needs a hand-written wrapper; no arrival-time delay on the direct path |
| 3 | Direct path written by hand (or isaac-audio-sensors core) | None | Yes | Yes | numpy / pip | -- / Apache-2.0 | -- / 2026-10-22 | Direction and distance only |
| 4 | gpuRIR | Box-room echoes only; no occlusion | Yes, with patterns | Trajectory filtering | pip from GitHub; needs CUDA Toolkit and compiler | AGPL-3.0 | no releases; last push 2026-08-25 | Box rooms; copyleft license |
| 5 | RLR-Audio-Propagation via Habitat-Sim | Best: ray traced with diffraction and transmission | Fixed layouts or Ambisonics | Yes | Only inside a Habitat-Sim source build | CC-BY-NC binaries | archived 2023-10-31 | Archived, non-commercial, heavy build |
| 6 | pygsound / GSound-SIR | Mesh rooms, specular and diffuse | Impulse responses; Ambisonics in GSound-SIR | Not stated | Old wheels / Conda source build | "Other" / Apache-2.0 bindings | 2022-02-03 / 2025-12-19 update | Stale or Conda-bound |

Sources for the table are the sections above (2.1 to 2.6).

Not usable as libraries: Resonance Audio (archived 2023, box reverb),
Project Acoustics (archived 2024, documentation gone), Omniverse audio (no
geometry effects, tied to Isaac's hardware needs), Treble (commercial,
cloud). Sources in 2.7 to 2.10.

For collision sounds: Clatter's command-line program first (Linux binary,
impact and scrape, callable from Python; unusual license), recorded clips
second, ObjectFolder 2.0 only if its objects are the ones in the scene.
Sources in 2.12.

### 4.2 Simulators with audio built in

| Rank | Simulator | Audio at the agent | Channels | Echoes from geometry | Collisions make sound | Python step, no display | Status | Conflicts with the machine |
|---|---|---|---|---|---|---|---|---|
| 1 | Habitat-Sim audio sensor | Impulse response per render | 1, 2, 4, 6, 8 or Ambisonics | Yes, with diffraction | No | Yes | Archived 2026-10-26 | Source build, sudo packages in docs, non-commercial audio binary |
| 2 | Unity + Steam Audio (+ MuJoCo plugin) | One listener's mix, per frame via AudioRenderer | Speaker or binaural mix | With plugin: occlusion and ray-traced echoes | Needs a script | Only with custom bridge; images need a display | Maintained | Editor desktop session; display for images |
| 3 | Isaac Sim 6.x | One listener; no microphone sensor | Speaker layout | No | Not found | Yes (per 60-isaac-check.md) | Maintained | 16 GB GPU minimum, driver |
| 4 | ThreeDWorld | Real time through the sound card only | Not stated | Box reverb, occlusion | Yes (Clatter) | No per-step audio; needs display | Long-term support; last release 2024-05-31 | Display server, sound device, real time |
| 5 | Sonicverse (iGibson) | Yes, 48 kHz at 10 Hz frames | Not stated | Resonance Audio | Not stated | Not stated | Last push 2023-03-18 | Source build of Resonance Audio |
| -- | Webots, Gazebo, AI2-THOR, Genesis, SPEAR | No usable microphone audio | -- | -- | -- | -- | -- | -- |

Sources for the table are the sections above (3.1 to 3.10).

## 5. Could not verify

- Nothing was installed or run. Whether pyroomacoustics can recompute
  impulse responses for a few sources and six microphones fast enough per
  tick, and how long a mesh room takes, is unknown.
- pyroomacoustics: whether microphone directional patterns apply under ray
  tracing and in mesh rooms (the docs warning says image-source only and is
  dated 2021; the changelog has since added more); whether `from_mesh`
  needs a closed mesh; whether results are bit-for-bit repeatable with a
  fixed seed and several threads.
- pyroomacoustics release date: PyPI says Dec 11, 2026, the changelog says
  2026-12-12.
- Steam Audio: whether the release zip contains Linux binaries (not
  opened); whether several listeners can be simulated in one pass; whether
  the raw impulse response can be read out; "no Python binding found" is
  two searches and one PyPI name, not proof that none exists.
- onda-labs-robot-hearing (the one project claiming MuJoCo plus a microphone
  array): page and API both returned 404.
  https://github.com/malessandro-ui/onda-labs-robot-hearing
- Treble: the original press release refused automated reading (HTTP 403)
  https://www.globenewswire.com/news-release/2026/12/10/3419042/0/en/treble-enables-robots-to-hear-showcases-acoustic-intelligence-platform-for-physical-ai-at-ces-2027.html
  ; price, license, release date, and whether anything runs locally are
  unknown.
- Project Acoustics: no official Microsoft retirement notice was read; the
  evidence is an archived repository, a vanished documentation page and one
  forum post.
- Omniverse: the "Boom Collision Audio" extension page (sounds on physics
  collisions) returned unrelated or empty content, so what it does is
  unknown. https://docs.omniverse.nvidia.com/extensions/latest/ext_boom.html
  Whether capture streamers work without a sound device or faster than real
  time is not stated.
- Webots: the rendered Microphone reference page is JavaScript-only and
  returned no text; the raw file microphone.md returned 404; the conclusion
  "no Microphone node" rests on the reference menu. How Speaker sound is
  routed (host sound card or otherwise) is not stated on the Speaker page.
- Unity: whether AudioRenderer works in a display-less player and faster
  than real time; whether the Steam Audio Unity plugin supports Linux
  players (the guide does not say); whether ML-Agents can carry audio.
- Unreal: no page was found describing audio capture from Python, or how
  many listeners can be recorded.
- Habitat-Sim: whether the audio build works on Ubuntu 24.04 with Python
  3.12 and without root; whether the Conda packages include audio; the
  release date of v0.3.4.
- Habitat-Sim audio sensor: whether several microphones at different points
  on the robot can be rendered in one step (SonicSim's "custom linear and
  circular microphone arrays" suggests yes, mechanism not read).
- AI2-THOR: no page states outright that audio is unsupported; the
  conclusion rests on the issue list and third-party papers.
- Clatter command-line program: sample rate, whether output is repeatable
  for the same arguments, and what the Hippocratic License permits for this
  project.
- RealImpact: the repository address tried returned 404; details are from a
  search excerpt. HEAR-Bench's simulator and "Play it by Ear" details are
  from search excerpts. OmniEcho (arXiv 2609.23407) was listed by a search
  and not read.
- torchaudio's room-impulse-response functions: the documentation address
  tried returned 404; not assessed.
- PyPI's normal project pages for pygsound and isaac-audio-sensors failed to
  load ("A required part of this site couldn't load"); the PyPI JSON
  records were read instead.
- MuJoCo: "no audio" rests on the changelog (4.2.0 back into 4.0.0) and the
  first page of an issue search that showed no audio items; older changelog
  entries were not read.
