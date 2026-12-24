# Recorded real-world egocentric sensor streams that could be replayed to the learner

Checked on 2026-12-15. Scope: recordings made in the real world from a moving point of view (a human head,
an infant head, or a robot), which the experiment platform could play back one tick at a time while the
learner predicts the next tick. Nothing was installed or downloaded; every fact below comes from a web page
read on that date, and the URL follows the claim.

How the pages were read: through an automated tool that fetches a page and summarizes it. Figures and quoted
phrases are as that tool reported them. Before any of them is cited in the paper, re-read it at the source.

## What the author should know from this angle

1. Every option in this file is a recording. The learner can predict the next tick but it cannot act, so it
   can never test a prediction by intervening, and it can only separate change it caused from change the
   world caused when the recording also logs the commands issued or the self-motion.
2. Two open robot recordings log the commands and are the closest match to a small legged robot: GrandTour
   (ANYmal quadruped, more than 5 hours, operator velocity commands, depth cameras, lidars, joint encoders)
   and SCAND (Spot quadruped and Jackal wheeled robot, 8.7 hours, joystick commands, campus crowds). A
   third, HuRoN, has 75 hours indoors with a 2-D lidar of the same class as the ROSpider's and wheel
   odometry; whether it stores the commands was not confirmed. FrodoBots-2K is far larger (about 2,000
   hours, driver inputs at 10 Hz) but is colour camera only, on city sidewalks.
3. Only one real-recording dataset carries the scoring-side ground truth the platform wants (identity and
   pose of every object in every frame): Aria Digital Twin, about 400 minutes in one furnished apartment and
   one office room with 398 tracked objects, 74 of which people pick up and move. Its rooms are physical but
   staged for capture inside company offices, so it sits between a lived-in home and a lab.
4. The infant head-camera corpora that matter for a developmental claim (BabyView, 2,701 hours released, with
   head-motion data; SAYCam, about 500 hours) both sit behind Databrary, which authorizes only investigators
   whose institution signs its access agreement. BabyView also restricts which AI tools may open the videos.
5. No public recording was found that was made by a small legged robot inside ordinary homes, and none at the
   camera height of the Mini Pupper or the ROSpider with both a depth camera and a 2-D lidar. The nearest
   sensor match in real homes, OpenLORIS-Scene, totals 37 minutes.
6. Recordings replay identically every time, need no graphics card, no root access and no simulator, so they
   are the cheapest first egocentric test. They complement an environment in which the learner acts; they do
   not replace one.

## The limit shared by every option in this file

- The learner cannot act. A prediction such as "if I move forward, Distance drops by 1" can be scored only
  on the occasions when the recorded body happened to move forward. The learner cannot choose the moment,
  repeat it, or try the opposite. This is a property of all recorded data and no dataset below escapes it.
- A logged command is the next best thing. If the recording stores what the body was told to do (a velocity
  command, a joystick deflection), that value can be given to the learner as one more input channel, reduced
  to a small alphabet (forward, back, turn left, turn right, stand). The learner then knows what "it" did,
  even though it did not choose it. Where only odometry or inertial data is logged, self-motion can still be
  recovered. Where neither is logged (most head-camera video), self-motion and world motion are mixed
  together in the pixels. (This paragraph is reasoning, not a sourced fact.)
- Things that respond to the agent (a pushed object, an opened door) appear only when the recorded human or
  robot happened to do that. Head-camera video of people is full of handled objects, but the hands belong to
  someone whose intentions are not logged. Robot navigation recordings almost never touch anything.
- Ground truth for scoring (object identities and poses) is absent from almost all of these recordings. The
  exceptions are named in their sections: Aria Digital Twin, HOT3D, HD-EPIC, CODa, JRDB.
- Stepping and reproducibility are not a problem for this family. A file is read frame by frame from Python
  with no display, and the same file gives the same bytes on every run provided the same decoder version is
  used for compressed video and images. (Reasoning, not measured here.)
- Cost of one tick was not found published for any dataset. It is the cost of decoding one frame from disk,
  with no physics and no rendering. Not measured here.

## Reading these files on the workstation without root

- ROS 1 bag files (SCAND, HuRoN, GrandTour's robot-format release, OpenLORIS-Scene, TUM RGB-D, MuSoHu, the
  Quadruped SLAM dataset) can be read without installing ROS. The Python package rosbags "does not have any
  dependencies on the ROS software stacks", reads and writes the ROS 1 and ROS 2 bag formats, needs Python
  3.10 or newer, is licensed Apache-2.0, and its latest version is 0.11.11 from 2026-11-27.
  https://pypi.org/project/rosbags/
- The MCAP project documents converting a ROS 1 bag to MCAP with its command-line tool (`mcap convert
  in.bag out.mcap`) and names the Python package mcap-ros1-support for reading the result. Whether that
  tool is a single self-contained program was not stated on the page read.
  https://mcap.dev/guides/getting-started/ros-1
- Project Aria recordings are in a format called VRS. The reader, projectaria-tools, is at version 2.4.1
  (2026-12-03), licensed Apache-2.0, with prebuilt Linux packages for Python 3.10 to 3.14.
  https://pypi.org/project/projectaria-tools/
  The Aria documentation lists Ubuntu 20.04 and 22.04 as supported, not 24.04, so an install on this
  machine is untested.
  https://facebookresearch.github.io/projectaria_tools/gen2/research-tools/dataset/pilot/download
- Several robot datasets are also published in the "LeRobot" layout, which is Parquet tables plus MP4 video;
  the platform already reads Parquet.
  https://huggingface.co/datasets/apairo-robotics/tartandrive_offroad
- Disk: the workstation has 902 GB free. Several datasets are larger than that in full (Ego4D 7.1 TB,
  GrandTour 2.11 TB, FrodoBots-2K 1 TB, Nymeria about 80 TB, Egocentric-10K 16.4 TB). All of them allow
  partial download. Sources are in each section.

## Comparison at a glance

Hours are totals. "Commands" means the instruction given to the body; "self-motion" means odometry, pose
or inertial data.

| Candidate | Point of view | Beyond colour video | Commands or self-motion | Hours | Access |
|---|---|---|---|---|---|
| GrandTour | ANYmal quadruped | 3 lidars, depth cameras, 8 inertial units, joint encoders | velocity commands, odometry, joints | over 5 | open download |
| SCAND | Spot quadruped, Jackal | 3-D lidar, inertial unit | joystick commands, odometry | 8.7 | open repository, licence not confirmed |
| HuRoN (SACSoN) | wheeled robot indoors | 2-D 360-degree lidar | wheel odometry; commands not confirmed | 75 | open, MIT |
| RECON | Jackal outdoors | 2-D lidar, thermal, GPS, inertial unit | velocity action interface; logging not confirmed | over 40 | open, MIT |
| FrodoBots-2K | small sidewalk robot | GPS, inertial unit, wheel speed | driver inputs at 10 Hz | about 2,000 | open, CC BY-SA 4.0 |
| TartanDrive 2.0 | off-road vehicle | 3 lidars, stereo, inertial unit | commands (seen in a third-party conversion) | 7 | open |
| CODa | campus robot | 3-D lidar, stereo, depth camera, inertial unit | poses only | 8.5 | open, non-commercial |
| MuSoHu | helmet on a walking person | 3-D lidar, stereo depth, 360 camera | derived odometry and actions | 20 | open, licence not stated |
| EgoWalk | chest rig on a walking person | stereo depth | odometry | 50 | open, licence not confirmed |
| OpenLORIS-Scene | wheeled robot in home, office, cafe, market | depth camera, 2-D lidar, inertial units | wheel odometry | 0.6 | form, licence not confirmed |
| NCLT | Segway robot, campus | 3-D and 2-D lidar, 360 camera, inertial unit | wheel odometry | 34.9 | open, ODbL |
| Aria Digital Twin | glasses, staged apartment and office | grey cameras, inertial units, gaze, depth and object ground truth | 6-axis head pose | about 6.7 | email and licence |
| Nymeria | glasses, 47 houses | inertial units, gaze, full-body motion | 6-axis head pose | 300 | email, non-commercial |
| Aria Everyday Activities | glasses, 5 indoor places | grey cameras, inertial units, gaze | head trajectory | over 7.5 | email, non-commercial |
| Ego4D | head cameras, 74 places | inertial data on 836 h, gaze on 45 h | partial | 3,670 | licence via Lab22 |
| Ego-Exo4D | glasses plus fixed cameras | inertial units, gaze, point clouds | yes (glasses) | 221 egocentric | licence via Lab22 |
| EPIC-KITCHENS-100 | head camera, 45 kitchens | gyroscope and accelerometer on part | partial | 100 | open, non-commercial |
| HD-EPIC | glasses, 9 kitchens | digital copy of each kitchen | not confirmed | 41 | not confirmed |
| EgoLife | glasses, one shared house for a week | gaze, inertial data recorded | not confirmed in the release | about 300 | open, MIT on the card |
| Visual Experience Dataset | head rig, ages 7 to 46 | eye tracking, tracking camera | odometry 200 Hz | 244 | CC BY; video on Databrary |
| BabyView | infant head camera | accelerometer, gyroscope about 200 Hz | head rotation only | 2,701 released | Databrary, institution must sign |
| SAYCam | infant head camera | none | none | about 500 | Databrary, institution must sign |
| EgoPet | cameras on pets | none | none | 84 | open, licence not stated |

## Family (a): cameras on adult human heads

### Ego4D

- What it is: a very large collection of everyday first-person video from many camera wearers around the
  world. The documentation gives "3,600 hrs (and counting)", 926 camera wearers, 74 locations in 9 countries.
  https://ego4d-data.org/docs/
  The paper gives 3,670 hours and 931 wearers. https://ar5iv.labs.arxiv.org/html/2110.07058
- How it models the real world: real recordings of unscripted daily life (household, outdoor, workplace,
  leisure). https://ar5iv.labs.arxiv.org/html/2110.07058
- Sensors: colour video from seven head-mounted camera models. Extra signals exist only on parts: inertial
  data on 836 hours, stereo on 80 hours, eye gaze on 45 hours, 3-D building scans for 491 hours, audio on
  2,535 hours. https://ar5iv.labs.arxiv.org/html/2110.07058
- Self-motion and commands: no commands (a person, not a robot). Inertial data is one CSV file per video
  with gyroscope and accelerometer columns; the rate is not stated, and the sample on the page steps by
  about 5 ms, which suggests about 200 Hz. https://ego4d-data.org/docs/data/imu/
- Length and continuity: "A typical raw video clip in our dataset lasts 8 minutes"; wearers recorded 1 to 10
  hours at a time. https://ar5iv.labs.arxiv.org/html/2110.07058
- What moves: expected from the scenario list: people, hands, handled objects, animals, vehicles (not
  itemized on the pages read). Nothing responds to the learner.
- Format and size: downloaded with a Python command-line tool from Amazon storage; full primary dataset
  about 7.1 TB, more than 30 TB with everything. https://ego4d-data.org/docs/start-here/
- Licence and access: a licence must be accepted. Access "has moved to Lab22". An individual may sign.
  Approval and credentials take about 48 hours and the credentials expire after 14 days.
  https://ego4d-data.org/docs/start-here/ and https://lab22.ai/ego4d (free of charge)
- Current state: maintained; version 2.0 and 2.1 updates are public. https://ego4d-data.org/docs/
- Fit and risks: no depth, no lidar, no odometry; self-motion only on a quarter of the hours; no object
  ground truth; faces blurred in public footage. Useful only as a large pool of ordinary scenes.
- Confidence: high on size and access route. Low on the licence terms (permitted uses, redistribution): the
  licence text itself was not read.

### Ego-Exo4D

- What it is: skilled human activities (cooking, repair, sport, music) recorded at once from glasses on the
  person and from fixed cameras around them. Version 2 has 5,035 takes and "1286.30 video hours (221.26
  ego-hours)"; takes last 1 to 42 minutes. https://docs.ego-exo4d-data.org/
- How it models the real world: real recordings in 131 real settings in 13 cities.
  https://docs.ego-exo4d-data.org/
- Sensors: the glasses give colour video, two grey wide-angle cameras, "7-channel audio, IMU, eyegaze" and
  3-D point clouds of the place. https://docs.ego-exo4d-data.org/
- Self-motion and commands: inertial data and gaze yes; no commands.
- Licence and access: same Lab22 route as Ego4D. https://docs.ego-exo4d-data.org/
- Fit and risks: activities are staged demonstrations of a skill in one spot, with little travel through
  space; the fixed cameras are a possible scoring-side view. Egocentric hours are modest.
- Confidence: high on figures; licence terms not read.

### EPIC-KITCHENS-100

- What it is: 100 hours of people cooking in their own kitchens, head camera, "45 kitchens - 4 cities",
  20 million frames. https://epic-kitchens.github.io/2026
  700 videos of variable length (so about 8.6 minutes each on average, my division).
  https://arxiv.org/abs/2006.13256
- How it models the real world: real recordings of unscripted activity in real homes.
- Sensors: full high-definition colour video. The later part of the collection also has "Gyroscope +
  accelerometer data"; the original part does not list it. https://epic-kitchens.github.io/2026
- Self-motion and commands: partial inertial data; no commands; rates not stated.
- What moves: hands, food, utensils, appliance doors, drawers, taps. Rich in objects that change state, all
  caused by the wearer.
- Format and size: open download from the University of Bristol data store or by torrent; 740 GB and 1.1 TB
  zipped for the two parts. https://epic-kitchens.github.io/2026
- Licence: Creative Commons Attribution-NonCommercial 4.0. No application. https://epic-kitchens.github.io/2026
- Current state: active; yearly challenges, the 2026 round was announced in February 2026.
  https://epic-kitchens.github.io/2026
- Fit and risks: one room type, hands always in view, no depth, no location signal. It is the easiest
  head-camera set to obtain.
- Confidence: high.

### HD-EPIC

- What it is: 41 hours of unscripted cooking over several days in 9 kitchens, recorded with Project Aria
  glasses, with a hand-built 3-D copy of each kitchen (413 fixtures) and labels for 20 thousand object
  movements. https://arxiv.org/abs/2502.04144 and https://hd-epic.github.io/
- How it models the real world: real recordings in real home kitchens, tied to a 3-D model of each kitchen.
- Fit and risks: the object-movement labels and the kitchen models are a possible scoring-side ground truth
  for "where did this object go". Licence, download route and whether the raw glasses files (with inertial
  data and head pose) are released were not confirmed.
- Confidence: medium; the release details are the weak point.

### Project Aria datasets (glasses made by Meta for research)

The Project Aria site lists nine datasets, one of them recorded with the second-generation glasses.
https://www.projectaria.com/datasets/
All need an email address to be submitted and a licence accepted. https://www.projectaria.com/datasets/aea/
The first-generation glasses carry one colour camera (110 degree view), two grey wide-angle cameras (150
degrees), two eye cameras, inertial units at 1 kHz and 800 Hz, barometer, magnetometer and 7 microphones.
https://www.projectaria.com/datasets/aea/

#### Aria Digital Twin (the one with full ground truth)

- What it is: people doing household activities in two real rooms that were also measured so precisely that
  every object's identity and position is known in every frame. "200 sequences (~400 mins)", 2 real indoor
  scenes, 398 objects of which 74 are dynamic. https://www.projectaria.com/datasets/adt/
  The documentation gives 236 sequences, an apartment with living room, kitchen, dining room and bedroom,
  and a one-room office. The counts on the two pages disagree.
  https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset
- How it models the real world: real sensor recordings in two physical, furnished rooms, with ground truth
  "generated using a motion capture system".
  https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset
  The dataset page says the scenes were "captured in Meta offices in North America".
  https://www.projectaria.com/datasets/adt/
  So this is a staged space built for capture, not a lived-in home. Of everything in this file it is the
  nearest to the "lab setup" the author wants to avoid, and it is listed first among the Aria sets only
  because of its ground truth.
- Sensors: colour camera, two grey cameras, two inertial streams, eye cameras.
  https://www.projectaria.com/datasets/adt/
- Ground truth, usable for scoring only: 6-axis device trajectory, 3-D object pose, 3-D human skeleton,
  3-D eye gaze, 2-D boxes, 2-D instance segmentation, depth map. https://www.projectaria.com/datasets/adt/
- Self-motion and commands: head pose in every frame; no commands.
- Length and continuity: about 2 minutes per sequence (400 minutes over 200 sequences, my division), all in
  the same two rooms, so the same objects recur across sequences.
- What moves: 74 objects that people pick up and move, and one or two people.
  https://www.projectaria.com/datasets/adt/
- Licence and access: email plus a dataset licence agreement; the terms were not read. A listing also exists
  on Hugging Face. https://www.projectaria.com/datasets/adt/
- Fit and risks: the best scoring ground truth of any recording found; depth here is ground truth, not a
  sensor the robot has. Short sequences; small total; two rooms.
- Confidence: high on content; licence terms not read.

#### Nymeria

- What it is: "300 hours of daily activity" by 264 people, each recording 15 minutes long, 1,200 sequences,
  in "50 indoor and outdoor locations" including 47 rented single-family houses.
  https://www.projectaria.com/datasets/nymeria/
- How it models the real world: real recordings in real houses and gardens.
- Sensors: glasses (colour, two grey cameras, eye cameras, two inertial units, magnetometer, barometer,
  audio), wristbands, and a body suit with 17 inertial trackers. https://www.projectaria.com/datasets/nymeria/
- Self-motion and commands: 6-axis device trajectory for the head and wrists, 400 km of travel in total; no
  commands. https://www.projectaria.com/datasets/nymeria/
- Ground truth: the 2026 extension adds 3-D object boxes and object meshes.
  https://github.com/facebookresearch/nymeria_dataset
- Size: about 80 TB per dataset for 1,100 sequences; sequences can be selected individually.
  https://github.com/facebookresearch/nymeria_dataset
- Licence: Creative Commons Attribution-NonCommercial 4.0, email required.
  https://www.projectaria.com/datasets/nymeria/
- Current state: maintained; a data fix is dated 2026-06-25. https://github.com/facebookresearch/nymeria_dataset
- Fit and risks: the largest set of people moving through ordinary homes with full head pose. A single
  sequence is roughly 70 GB by division, so only a handful fit comfortably.
- Confidence: high.

#### Aria Everyday Activities

- What it is: 143 recordings of daily activities in 5 indoor locations, over 7.5 hours in total, with 53
  sequences where two people record at once. https://huggingface.co/datasets/projectaria/aria-everyday-activities
- Extras: per-frame head trajectory in a shared frame per location, eye gaze, sparse 3-D points, speech
  transcripts. https://www.projectaria.com/datasets/aea/
- Licence: non-commercial research only, no redistribution, no product development.
  https://www.projectaria.com/datasets/aea/license/
- Fit and risks: small; no object ground truth. A reasonable first file for testing the VRS reader.
- Confidence: high.

#### HOT3D

- What it is: over 800 minutes of hands manipulating 33 objects, recorded with Aria glasses and a Quest 3
  headset, with hand and object poses from motion capture. https://www.projectaria.com/datasets/hot3d/
- Licence: recordings and object annotations under CC BY-SA, hand annotations under CC BY-NC-SA.
  https://projectaria.com/datasets/hot3D/license
- Fit and risks: table-top manipulation in a capture studio, which is the "lab setup" the author wants to
  avoid. Listed for completeness.
- Confidence: medium.

#### Aria Gen 2 Pilot Dataset (the newest)

- What it is: 12 sequences of four people (cleaning, cooking, eating, playing, walking outside) wearing the
  second-generation glasses. https://www.projectaria.com/datasets/gen2pilot/ and
  https://facebookresearch.github.io/projectaria_tools/gen2/research-tools/dataset/pilot/download
- Sensors: colour camera at 10 frames per second, four grey cameras at 30, eye cameras, two inertial units
  at 800 Hz, magnetometer, barometer, GPS at 1 Hz, heart-rate sensor, 8 microphones; computed depth maps
  from the two front cameras. https://www.projectaria.com/datasets/gen2pilot/
- Licence: Creative Commons Attribution-NonCommercial 4.0. https://www.projectaria.com/datasets/gen2pilot/
- Fit and risks: tiny; total duration not stated.
- Confidence: medium.

### EgoLife

- What it is: six people living together in one house for a week, each wearing glasses about 8 hours a day:
  "~50 hours of footage (7 days x 8 hours) per participant", plus 15 fixed cameras in the house.
  https://egolife-ai.github.io/
- How it models the real world: real recordings of ordinary shared living in a real house.
- Why it stands out: it is the longest continuous exposure to one place found in this search. Most other
  sets are minutes per place.
- Sensors: the project page says the glasses record video, gaze and inertial data. https://egolife-ai.github.io/
- Release: 512 GB on Hugging Face, 32,001 rows, licence shown as MIT, with the note "Data cleaning, stay
  tuned!". https://huggingface.co/datasets/lmms-lab/EgoLife
- Fit and risks: it was not confirmed that the gaze, the inertial data or head pose are in the public
  release; it may be video clips only. 512 GB is more than half the free disk. Six wearers in one house give
  six viewpoints on the same objects and events.
- Confidence: medium; what the release actually contains is the weak point.

### Visual Experience Dataset

- What it is: 717 sessions and 244 hours of everyday activity from 56 people aged 7 to 46, built by vision
  scientists to study what the eyes actually see. Sessions last 1 to 73 minutes, mean 19 minutes.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11466363/
- How it models the real world: real recordings, 351 sessions indoors and 278 outdoors.
- Sensors: world camera at 30 Hz and 2,048 x 1,536 pixels; both eyes filmed at 120 frames per second; a
  tracking camera giving odometry at 200 Hz, gyroscope at about 200 Hz and accelerometer at about 60 Hz.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11466363/
- Self-motion and commands: head position and rotation at 200 Hz and where the eyes point; no commands.
- Licence and access: Creative Commons Attribution 4.0 for all content. The gaze and tracking files are on
  the Open Science Framework; the videos are on Databrary (volume 1612).
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11466363/
- Fit and risks: the only human set here that pairs video with both head odometry and eye direction, which
  matters if the project wants to compare against human gaze. Whether the videos can be downloaded without
  Databrary authorization was not confirmed.
- Confidence: medium; the video access level is the weak point.

### Newer very large collections (rejected for this purpose)

- Egocentric-10K: 10,000 hours from head cameras on factory workers in 85 factories, 1080p at 30 frames per
  second, median clip 180 seconds, no audio, no inertial data or depth mentioned, Apache 2.0, 16.4 TB.
  https://huggingface.co/datasets/builddotai/Egocentric-10K
  Reason to reject: factory hand work only, colour video only.
- Xperience-10M: 10,000 hours with fisheye and stereo cameras, stereo depth, pose, body motion and inertial
  data, about 1 PB, for "research and other non-commercial uses", access by manual review with a signed
  agreement that "may be required". https://huggingface.co/datasets/ropedia-ai/xperience-10m
  Reason to reject for now: gated and far too large; note it as the only large human set with depth.
- EgoPet: about 84 hours, 6,646 clips averaging 45.55 seconds, from cameras worn by pets, taken from TikTok
  and YouTube; no inertial data; motion paths are estimated from the video. https://www.amirbar.net/egopet/
  Why it is mentioned: it is the only collection at the eye height of a small four-legged animal. Reason to
  reject: short clips, no sensors beyond video, licence not stated, video scraped from social media.

## Family (b): cameras on infant and child heads

### Databrary, the gate in front of this whole family

- SAYCam, BabyView and the videos of the Visual Experience Dataset are hosted on Databrary, a restricted
  library for research video. https://babyview-project.github.io/access
- Who can get in: the Databrary FAQ answers "No" to authorizing a person who is not associated with an
  institution. The institution must have an ethics board, the applicant must have principal-investigator
  status or be eligible to do independent research there, and an official of the institution must sign the
  Databrary Access Agreement. Students and staff get in as affiliates sponsored by an authorized
  investigator. https://databrary.github.io/guide/more-information/faq.html and
  https://databrary.github.io/guide/getting-started/researchers.html
- Use limits: "Data on Databrary is provided for non-commercial and non-personal use only".
  https://databrary.github.io/guide/more-information/faq.html
- Downloading: the current system ("Databrary 2.0", launched 2025-03-07) lets a logged-in user build a zip
  of a session or a whole volume; a scripting interface was in a pilot for selected researchers as of
  October 2025. https://databrary.github.io/guide/quick-start-2.0.html
- Consequence: without an institution that will sign, the infant corpora are out of reach, whatever their
  scientific fit.

### BabyView

- What it is: head-camera video from infants and toddlers at home, recorded by families over many months.
  As of the page update of 2026-12-09 the project had collected 4,219 hours from 99 children. The latest
  public release ("2026.1", released October 2026) has 2,701 hours from 50 children; a 3,985-hour release
  is under embargo; a separate preschool-classroom set has 31 hours from 26 children.
  https://babyview-project.github.io/dataset
- How it models the real world: real recordings of infants' ordinary days at home. This is the closest thing
  available to the visual input the project's developmental story is about.
- Sensors: a small action camera on a soft helmet, mounted upright, with an "effective view angle of 100
  degrees vertical by 75 degrees horizontal". https://arxiv.org/html/2406.10447v2
  The camera has a built-in accelerometer and gyroscope. https://babyview-project.github.io/camera
- Self-motion and commands: the inertial data is published separately as merged CSV files at about 200 Hz
  with accelerometer, gyroscope, gravity and camera orientation.
  https://babyview-project.github.io/dataset (hosted at https://stanford.redivis.com/datasets/e7we-asyc0tmc7)
  It gives head rotation well; it does not give position. No commands.
- Length and continuity: "continuous 45-60 minute recordings on a standard charge"; families asked for at
  least 45 minutes a week; children aged about 6 months to 3 years. https://arxiv.org/html/2406.10447v2
  So: many sessions of under an hour, in the same few homes, over months.
- What moves: caregivers, siblings, pets, the infant's own hands, toys and food being handled.
- Extras: automatic speech transcripts with speaker labels; vocabulary questionnaires every 3 months.
  https://babyview-project.github.io/dataset
- Licence and access: Databrary volume 1882 (main) and 1856 (preschool). "Your institution signs the
  Databrary Access Agreement". "Databrary requires approval from your institution (usually your IRB) before
  you conduct research with shared data." The access page also says that coding assistants may open the
  material only if the model runs locally or under terms that bar the provider from training on inputs.
  https://babyview-project.github.io/access
- Current state: active; collection continues through the 2026-2027 academic year.
  https://babyview-project.github.io/dataset
- Fit and risks: scientifically the most relevant recording for a claim about development. No depth, no
  lidar, no position. The gate is institutional, and the AI-tool restriction bears directly on how this
  project is run. Total download size was not found.
- Confidence: high on figures and access rules. The access terms for the inertial files on Redivis were not
  readable.

### SAYCam

- What it is: head-camera video from three children, about two hours a week from about 6 to 32 months of
  age; "over 1,800 videos with more than 460 unique recording sessions, yielding well over 500 hr".
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/
  Per child about 221, 141 and 137 hours. https://arxiv.org/pdf/2007.16189.pdf (from a search summary)
- How it models the real world: real recordings in and around homes, cars, neighbourhoods; one family lived
  on a rural property with animals. https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/
- Sensors: a small camcorder on a headband with a fisheye lens, 109 by 70 degrees, 480 lines, up to 30
  frames per second and sometimes about 20. No inertial data is mentioned.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/
- Self-motion and commands: none.
- Length and continuity: sessions mostly 60 to 80 minutes, stored in files of at most 30 minutes.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/
- Extras: about 28 percent of videos tagged for place, activity and objects; about 16.5 percent transcribed.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/
- Licence and access: Databrary (volume 564), authorized investigators only.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/
- Fit and risks: low resolution, timestamps burned into the frame, no self-motion signal at all. BabyView
  supersedes it on every technical count; SAYCam's advantage is that it follows the same three children for
  two years and has been used in many published learning studies.
- Confidence: high.

### Other infant head-camera collections

- The BabyView paper's comparison table lists only SAYCam as another infant egocentric dataset, and notes
  that an earlier collection by Bergelson and Aslin is also distributed through Databrary. It says most
  earlier head-camera studies did not obtain consent for sharing and are unavailable for re-analysis.
  https://arxiv.org/html/2406.10447v2
- A one-child set of 70 hours recorded with a different camera ("Ego-SingleChild") is part of the BabyView
  release. https://arxiv.org/html/2406.10447v2
- No infant head-camera collection was found outside Databrary.

## Family (c): streams recorded by robots, with commands or odometry

### GrandTour (legged robot, the closest match to the target)

- What it is: an ANYmal D quadruped carrying a large sensor box, walked through many places by an operator.
  "49 missions, >10 km, >5 h". https://arxiv.org/html/2602.18164
- How it models the real world: real recordings in real places: alpine terrain, forests, demolished
  buildings, urban areas, construction sites; 16 of the missions are tagged indoor.
  https://arxiv.org/html/2602.18164
- Sensors: three lidars at 10 Hz each; colour cameras at 10 frames per second; a stereo depth camera at 15;
  depth cameras around the body; inertial units from 100 to 500 Hz. https://arxiv.org/html/2602.18164
  The project page counts "3 LiDAR, 10 Cameras, 1 RGB-D Camera, 6 Depth Cameras, 8 IMUs, 12 Proprioception
  (Position, Velocity, Force), Dual RTK-GPS". https://grand-tour.leggedrobotics.com
- Self-motion and commands: joint positions, velocities and torques for all 12 joints, and "the
  operator-issued twist command", are logged; rates not stated. https://arxiv.org/html/2602.18164
  The published files for one mission include streams named anymal_command_twist, anymal_state_odometry,
  anymal_state_actuator, anymal_imu and six depth_camera streams.
  https://huggingface.co/datasets/leggedrobotics/grand_tour_dataset/tree/main/2024-11-11-16-14-23/data
- Ground truth: position from a surveying total station at 20 Hz and satellite positioning; no object
  labels. https://arxiv.org/html/2602.18164
- Length and continuity: missions of roughly 3 to 16 minutes (172 to 946 seconds in the paper's table);
  some sites have several missions (names such as CON-1 to CON-4). https://arxiv.org/html/2602.18164
- What moves: people, cars, construction machinery and workers, smoke in two missions; most missions are
  static scenes. https://arxiv.org/html/2602.18164
- Format and size: a robot-software-independent release on Hugging Face (2.11 TB, array files and JPEG,
  so about 43 GB per mission by division) and ROS 1 bags from the university's own server after
  registration through a form; a ROS 2 version is "coming soon".
  https://huggingface.co/datasets/leggedrobotics/grand_tour_dataset and
  https://github.com/leggedrobotics/grand_tour_dataset
- Licence: the project page says data is CC BY-SA 4.0 and software MIT; the Hugging Face card says "mit".
  The two disagree. https://grand-tour.leggedrobotics.com
- Current state: active; paper revised 2026-07-08; news item dated 2026-07-16.
  https://arxiv.org/abs/2602.18164 and https://grand-tour.leggedrobotics.com
- Fit and risks: it is the only open legged-robot recording found with commands, joints, depth cameras and
  lidar together. The robot is a large industrial quadruped, so its cameras sit well above the height of a
  Mini Pupper; total duration is small; mostly outdoors; no homes. Its lidars are 3-D, so a 2-D lidar like
  the ROSpider's would have to be approximated by taking one horizontal slice (reasoning, not tested).
- Confidence: high.

### SCAND (Socially Compliant Navigation Dataset)

- What it is: people driving two robots by joystick through a university campus among pedestrians. "25
  miles and 8.7 hours of robot driven trajectories", 138 trajectories, on a wheeled Clearpath Jackal and a
  legged Boston Dynamics Spot. https://www.cs.utexas.edu/~xiao/SCAND/SCAND.html
- How it models the real world: real recordings indoors and outdoors on a real campus, including two
  crowded football game days. https://www.cs.utexas.edu/~xiao/SCAND/SCAND.html
- Sensors: 3-D lidar at 10 Hz, a front colour camera at 20 Hz, an inertial unit at 16 Hz on both robots;
  on the Jackal a stereo camera at 20 Hz and wheel odometry at 30 Hz; on the Spot five body cameras at 5 Hz,
  visual odometry and leg joint angles. https://ar5iv.labs.arxiv.org/html/2203.15041
- Self-motion and commands: joystick commands are recorded (rate not stated), with odometry.
  https://ar5iv.labs.arxiv.org/html/2203.15041
- Length and continuity: about 3.8 minutes per trajectory on average (my division).
- What moves: crowds of pedestrians, from sparse to very dense.
- Format: ROS 1 bag files. https://ar5iv.labs.arxiv.org/html/2203.15041
- Licence and access: on the Texas Data Repository (doi:10.18738/T8/0PRYRH). The repository page refused
  the automated reader, so the licence is not confirmed. https://www.cs.utexas.edu/~xiao/SCAND/SCAND.html
- Fit and risks: commands plus a legged body plus real crowds. Whether the depth channel of the front camera
  was recorded is unclear (the paper's table says colour-and-depth camera, its text says colour). No object
  ground truth beyond per-trajectory tags.
- Confidence: medium; licence and depth are the weak points.

### HuRoN, the dataset of the SACSoN project (indoor, closest lidar match)

- What it is: a wheeled robot driving itself around university buildings among people. "75 hours and 58
  kilometers", collected over 24 days in 5 environments across 3 buildings, with "over 4000 interactions
  with humans". https://sites.google.com/view/sacson-review/huron-dataset
- How it models the real world: real recordings inside real, occupied buildings.
- Sensors: a 360-degree spherical camera, a 170-degree fisheye camera, a 2-D lidar (RPLiDAR S1), wheel
  odometry. The robot base is not named on the page.
  https://sites.google.com/view/sacson-review/huron-dataset
- Self-motion and commands: wheel odometry yes. The robot drove under its own policy; whether the velocity
  commands are in the files was not confirmed.
- What moves: people walking past and around the robot; pedestrian boxes and positions are provided, derived
  by automatic detectors. https://sites.google.com/view/sacson-review/huron-dataset
  A public robot-data catalogue describes the set as "office navigation".
  https://www.tensorflow.org/datasets/catalog/berkeley_gnm_sac_son
- Format: ROS 1 bag files with compressed images, published at low resolution for privacy.
  https://sites.google.com/view/sacson-review/huron-dataset
- Licence: MIT. https://sites.google.com/view/sacson-review/huron-dataset
- Fit and risks: the 2-D lidar is the same class of sensor as the ROSpider's (that this lidar model scans
  a full 360 degrees is general knowledge about the model, not from the page), and 75 hours in five places
  is unusually long exposure per place. No depth camera; images are deliberately small; file
  size not stated. A cut-down copy (120 x 160 pixel images, positions and headings, 7 GiB) is in a public
  robot-data catalogue. https://www.tensorflow.org/datasets/catalog/berkeley_gnm_sac_son
- Confidence: medium; command logging is the weak point.

### RECON

- What it is: a Clearpath Jackal exploring outdoor sites on its own: "over 5000 self-supervised
  trajectories", "over 40 hours", 9 environments, collected over 18 months.
  https://ar5iv.labs.arxiv.org/html/2104.05859
- Sensors: "a pair of stereo RGB cameras, thermal camera, 2D LiDAR, GPS and IMU".
  https://ar5iv.labs.arxiv.org/html/2104.05859
- Self-motion and commands: the robot was driven through a linear and angular velocity interface; whether
  those commands are stored was not stated on the pages read.
- Length and continuity: about 30 seconds per trajectory (my division). Short clips.
- Format, size and licence: one 50 GB archive, MIT licence.
  https://sites.google.com/view/recon-robot/dataset
  A cut-down copy (120 x 160 pixel images, 11,834 episodes, 18.73 GiB) records the "action" as the next
  position, not the velocity command. https://www.tensorflow.org/datasets/catalog/berkeley_gnm_recon
- Fit and risks: outdoor scrubland and car parks, mostly static; very short trajectories. It has the 2-D
  lidar and colour pairing, without depth.
- Confidence: medium.

### The combined navigation collections built on these (GNM, ViNT, NoMaD)

- What they are: a code release that trains one navigation model on RECON, TartanDrive, SCAND, a modified
  GoStanford set and HuRoN together. Its processed form is, per trajectory, a folder of forward-camera JPEG
  frames plus one file of positions and headings. https://github.com/robodhruv/visualnav-transformer
- Why it matters here: it is a ready recipe for bringing several robot recordings into one "image plus
  odometry" shape. It drops lidar, depth, inertial data and the original commands, so it is a lowest common
  denominator. Code licence MIT. https://github.com/robodhruv/visualnav-transformer
- Confidence: high.

### FrodoBots-2K (the largest robot recording with driver inputs)

- What it is: "~2,000 Hrs" of small sidewalk robots driven remotely by players of an online game in "10+
  cities" (Madrid, London, Stockholm, Wuhan, Berlin, Palo Alto and others), more than 9,000 driving
  sessions. https://huggingface.co/datasets/frodobots/FrodoBots-2K
- How it models the real world: real recordings on real city sidewalks.
- Sensors: front camera, typically 20 frames per second at 1024 x 576; rear camera at 540 x 360; GPS at
  1 Hz; accelerometer at 100 Hz; gyroscope and magnetometer at 1 Hz; microphone; speed of each of the four
  wheels. https://huggingface.co/datasets/frodobots/FrodoBots-2K
- Self-motion and commands: the driver's control inputs at 10 Hz, plus wheel speeds.
  https://huggingface.co/datasets/frodobots/FrodoBots-2K
- Length and continuity: about 13 minutes per session on average (my division).
- What moves: expected: pedestrians and street traffic (not itemized on the page read).
- Format and size: a CSV index of download links and a helper notebook; 1 TB.
  https://huggingface.co/datasets/frodobots/FrodoBots-2K
- Licence: CC BY-SA 4.0, no application. https://huggingface.co/datasets/frodobots/FrodoBots-2K
- Fit and risks: a small ground robot with a logged action at every tick, in huge volume (the camera height
  was not confirmed). Outdoor only; colour only; cheap sensors with a 1 Hz gyroscope; the card's status note dates from May
  2024 (1,300 hours ready then). 1 TB exceeds the free disk, so a subset would be taken.
- Confidence: medium; the exact form of the control values was not read.

### TartanDrive 2.0

- What it is: seven hours of an all-terrain vehicle driven off-road at up to 15 m/s, with three lidars added
  to stereo cameras, inertial, GPS and suspension sensors. https://arxiv.org/abs/2402.01913
- Format and licence: ROS bags or a simpler per-frame layout, fetched with a Python tool; repository licence
  MIT. https://github.com/castacks/tartan_drive_2.0
  A third-party conversion to Parquet plus video exists: 55 episodes, 123,786 frames at 10 per second, with
  the action given as linear and angular velocity, 13.3 GB, CC BY 4.0.
  https://huggingface.co/datasets/apairo-robotics/tartandrive_offroad
- Fit and risks: commands are logged, but the scene is forest trails from a fast vehicle, with nothing that
  moves on its own. Rejected as far from a small indoor robot; the 13.3 GB conversion is a convenient file
  for a first test of replaying a Parquet recording with actions.
- Confidence: medium.

### CODa (UT Campus Object Dataset)

- What it is: "8.5 hours of multimodal sensor data" from a robot on a university campus, with "1.3 million
  3D bounding box annotations" for 53 object classes over 58 minutes, and instance identities.
  https://amrl.cs.utexas.edu/coda/
- Sensors: 128-beam 3-D lidar and two colour cameras at 10 frames per second, a colour-and-depth camera at
  7, an inertial unit at 40 Hz. https://arxiv.org/abs/2309.13549
- Self-motion and commands: globally consistent 6-axis robot poses; joystick commands not mentioned.
  https://amrl.cs.utexas.edu/coda/
- What moves: expected: pedestrians and vehicles among the 53 labelled classes (not itemized on the page
  read); the same routes are repeated across weather and time of day. https://amrl.cs.utexas.edu/coda/
- Licence: CC BY-NC-SA 4.0; Texas Data Repository (doi:10.18738/T8/BBOQMV). https://amrl.cs.utexas.edu/coda/
- Fit and risks: one of the few robot recordings with object identities for scoring, and with repeated
  visits to the same places. No commands.
- Confidence: high.

### MuSoHu and EgoWalk (a person carrying robot sensors)

- MuSoHu: a helmet with a 3-D lidar, a stereo depth camera with inertial unit, a 360-degree camera and a
  microphone array, worn by people walking in public: "~100 km, 20 hours, 300 trials, 13 humans", indoors
  and outdoors around Washington DC. Odometry and derived actions (linear and angular velocity) are
  provided. ROS bags; licence not stated. https://people.cs.gmu.edu/~xiao/Research/MuSoHu/
- EgoWalk: 50 hours of people walking in Moscow with a chest-mounted stereo camera giving colour, depth and
  odometry, recorded at 30 frames per second and reduced to 5; faces blurred; hosted on Hugging Face;
  dataset licence not confirmed. https://arxiv.org/html/2505.21282v1 and https://huggingface.co/EgoWalk
- Fit and risks: real places with depth and odometry and natural human routes, but the "actions" are
  derived from the motion after the fact and the viewpoint is adult height.
- Confidence: medium.

### OpenLORIS-Scene (closest sensor match in real homes, but tiny)

- What it is: a wheeled service robot recorded repeatedly in an office, a corridor, a two-bedroom home, a
  cafe and a market: "22 sequences in total", "2244 seconds". https://ar5iv.arxiv.org/html/1911.05603
- How it models the real world: real recordings in real, lived-in places, repeated so that the same place is
  seen changed.
- Sensors: colour and depth at 30 frames per second and 848 x 480, a stereo fisheye tracker, two inertial
  units, wheel odometry at 20 Hz, a 2-D lidar at 40 Hz with a 270-degree view; cameras about 1 m high.
  https://lifelong-robotic-vision.github.io/dataset/scene
- What moves: people walking; between sessions furniture is moved, curtains and sheets changed, goods on
  shelves changed, lighting changed. https://ar5iv.arxiv.org/html/1911.05603
- Access: a web form (the email field may be left blank), then a file-sharing download; licence not
  confirmed; whether the project is still maintained was not checked. The paper dates from 2019.
  https://lifelong-robotic-vision.github.io/dataset/scene
- Fit and risks: depth camera plus 2-D lidar plus odometry plus inertial data in a real home is exactly the
  ROSpider's sensor set. But 37 minutes in total is two orders of magnitude short of "tens of thousands of
  ticks in one place", and no commands are logged.
- Confidence: high on content, low on licence.

### Older long robot recordings in one place

- NCLT: a Segway robot driven around one university campus in 27 sessions over 15 months; each session about 1.29 hours; 34.9 hours and 147.4 km in total. 3-D lidar, two 2-D lidars, a
  six-camera omnidirectional rig, inertial unit, wheel odometry, GPS. Open Database License.
  https://robots.engin.umich.edu/nclt/
  Fit: the longest repeated exposure to one place among the robot sets; no depth camera, no commands
  mentioned.
- MIT Stata Center: a PR2 robot in a 10-storey building, 38 hours and 42 km, lidar, stereo camera and
  odometry, position ground truth to about 2 cm, CC BY 3.0. The page says "this dataset is now inactive"
  and warns of calibration and timing faults. https://projects.csail.mit.edu/stata/
  Rejected: unmaintained, and the download was not confirmed to work.
- TUM RGB-D: hand-held and robot-carried depth-camera sequences at 640 x 480 and 30 Hz with motion-capture
  ground truth at 100 Hz, CC BY 4.0. https://cvg.cit.tum.de/data/datasets/rgbd-dataset
  The robot sequences last 73 to 156 seconds and the moving-person sequences 24 to 142 seconds.
  https://cvg.cit.tum.de/data/datasets/rgbd-dataset/download
  Rejected as a main source (recorded under a motion-capture system, very short); useful as a small,
  permissively licensed
  file for testing a depth-camera reader.
- Long-term office patrol sets from the STRANDS project (a robot photographing the same office locations
  every few minutes for days or weeks) exist but were only seen in a search summary, not read.
  https://strands.readthedocs.io/en/latest/datasets/

### JRDB

- What it is: recordings from a social robot called JackRabbot, with 60,000 annotated frames and millions
  of person boxes, actions and poses. https://jrdb.erc.monash.edu/
- Licence and access: CC BY-NC-SA 3.0; an account is required. https://jrdb.erc.monash.edu/
- Fit and risks: strong ground truth for people only; sensor rates, odometry and total duration were not on
  the page read.
- Confidence: low on sensors.

### Small recordings from quadrupeds, built for testing position estimation

- Quadruped SLAM dataset: a Unitree Go2 with a lidar, inertial unit, joint encoders and foot contact at
  about 500 Hz, 22 sequences across a campus (corridors, stairs, underground parking, grass), ROS 1 bags,
  no camera mentioned, no command stream listed, licence not stated.
  https://github.com/EN3D-Lab/Quadruped-SLAM-dataset
- CEAR: a Mini Cheetah with event camera, depth camera, inertial unit, lidar and joint encoders, "more than
  100 sequences" indoors and outdoors, including bounding and backflips; licence and download not on the
  page read. https://arxiv.org/abs/2404.04698
- FusionPortableV2: hand-held, wheeled, car and Unitree A1 quadruped carriers with lidar, stereo cameras,
  event cameras, inertial unit, joint encoders; licence not stated.
  https://fusionportable.github.io/dataset/fusionportable_v2/
- M3ED: car, drone and Spot quadruped with event cameras, 64-beam lidar at 10 Hz and ground-truth poses,
  some indoor quadruped sequences, CC BY-SA 4.0. https://m3ed.io/
- Fit and risks, all four: they show what a walking body does to a camera and an inertial unit (shake,
  pitch, footfall), which is worth a look before buying a robot. They are short, built around difficult
  motion, and have no commands or object content. Rejected as main sources.

### Announced but not available

- LynxScenes: 833.6 hours from a wheel-legged robot in outdoor spaces shared with people, four fisheye
  cameras, two lidars, inertial unit, odometry and robot states; "planned for public release".
  https://arxiv.org/abs/2610.18093
- R-KNav: 10,000 hours from a fleet of sidewalk delivery robots, four cameras, speed commands and odometry,
  in Parquet-plus-video form; only a 30-minute sample is public, the rest on request under a custom
  licence. https://huggingface.co/datasets/robotcom/R-KNav_sample
- CoEgoGuide: a quadruped guide-dog robot with a paired view from the person it leads, 9.79 hours, 178
  trajectories, three European cities; submitted 2026-12-11; no download found.
  https://arxiv.org/abs/2612.19403

## What this adds up to

- For a first open-loop egocentric run that resembles the target robot: one GrandTour mission from the
  Hugging Face release (open, about 43 GB, depth cameras, commands, joints) or a few SCAND bags (commands,
  crowds, a Spot body). Both give the learner the recorded command as an input.
- For scored runs where the scoring side knows every object: Aria Digital Twin. It is the only real
  recording found where "which blob is which object, and where is it" is known exactly, and the objects are
  moved by people, so things change for reasons other than self-motion. The price is that its rooms are
  staged for capture, which runs against the author's preference for ordinary places.
- For long exposure to one ordinary place: HuRoN (75 hours in 5 building areas, robot, 2-D lidar), EgoLife
  (one house, one week, six wearers) and NCLT (one campus, 27 sessions).
- For the developmental argument: BabyView, if an institution will sign for access and the AI-tool rule can
  be met. Otherwise no infant recording is obtainable.
- Gaps no dataset fills: a small legged robot in ordinary homes; a camera 10 to 25 cm above the floor with
  depth and 2-D lidar; any recording in which objects respond to the recorder and the cause is logged. Those
  need a simulator or the physical robot.

## Not checked

- The licence text for Ego4D and Ego-Exo4D (permitted uses, redistribution). The published draft is a PDF
  that could not be read with the tools on this machine. https://ego4d-data.org/pdfs/Ego4D-Licenses-Draft.pdf
- The licence terms for Aria Digital Twin and whether the Hugging Face listings of the Aria datasets are
  open or gated.
- The licence of SCAND: the repository page returned "403 Forbidden" to the automated reader.
  https://dataverse.tdl.org/dataset.xhtml?persistentId=doi:10.18738/T8/0PRYRH
- Whether SCAND contains the depth channel of its front camera, the rate of its joystick stream, and the
  names of its bag topics.
- Whether HuRoN and RECON store the velocity commands, and the file format inside the RECON archive.
- The rate of GrandTour's command and joint streams, and which of the two stated data licences applies.
- The exact form of FrodoBots-2K control values, the robot's camera height, and whether the remaining 700
  hours noted in May 2024 were published.
- What the EgoLife public release contains beyond video (gaze, inertial data, head pose) and how its 32,001
  rows map to continuous time.
- Whether the Visual Experience Dataset videos on Databrary can be downloaded without authorization.
- The access terms of the BabyView inertial files on Redivis (the page did not render), the BabyView total
  download size, native camera resolution and frame rate.
- HD-EPIC licence, download route and raw-file contents.
- OpenLORIS-Scene licence and current download status; MuSoHu, EgoWalk, EgoPet, Quadruped SLAM, CEAR and
  FusionPortableV2 licences.
- JRDB sensors, rates, durations and odometry; the STRANDS long-term office sets; any recording from a
  vacuum-cleaner-height robot in homes (one search found none).
- Whether projectaria-tools installs on Ubuntu 24.04, and the decode cost of one tick for any dataset:
  nothing was installed or run.
- Whether the author has an institution that can sign the Databrary Access Agreement. This decides whether
  family (b) is available at all.
