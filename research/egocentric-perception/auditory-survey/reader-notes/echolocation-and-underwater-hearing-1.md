# Echolocation and underwater hearing -- reading list 1 -- reader notes

Scope of this list: 32 papers, mostly behavioral classics on bat sonar (1941-1992), four human
echolocation classics plus one review, one whale paper, and four recent bat papers.

Source-read marks used below:
- [full text] = methods and results read directly.
- [full text via extractor] = the open publisher or PubMed Central page was read through an
  automated page reader that returns extracted answers; numbers are as relayed and were not
  checked against the page by eye.
- [partial text] = only some pages of the paper were in the free copy.
- [abstract] = abstract only. [title only] = nothing but the title was read; anything said about
  such a paper is labeled as coming from a secondary source or is left unsaid.

Overall warning: this list is almost entirely behavior. It says a great deal about what the
animal can use and very little about which station or cell type extracts it. Where a station is
named below it is nearly always the authors' inference, not a recording.

## 1. Findings by question

### Q1. Echo features bats extract, station and mechanism

- Echo delay (target range) is discriminated to 1-3 cm, and errors follow the autocorrelation
  function of the bat's own call.
  - Simmons 1971 [26718], Eptesicus fuscus and Phyllostomus hastatus, adults, n not in abstract,
    two-choice nearer/farther discrimination; errors "predicted accurately by the autocorrelation
    functions of their sonar cries" [abstract].
  - Simmons 1973 [26723], E. fuscus, P. hastatus, Pteronotus suapurensis, Rhinolophus
    ferrumequinum, n not in abstract, simultaneous discrimination; all resolve 1-3 cm; acuity
    independent of absolute range in the first three; in Eptesicus the cue is echo arrival time;
    Rhinolophus uses only the FM part of its long CF/FM call for ranging, Pteronotus its whole
    short CF/FM call [abstract].
  - Station and mechanism: none recorded. "Neural equivalent of a matched filter" is an inference
    from the match between behavior and a correlation function.
- Sub-microsecond changes in echo delay are detected when delay alternates from echo to echo
  ("jitter").
  - Simmons 1979 [27914], E. fuscus, n not in abstract; threshold 500 ns; performance curve
    matches the half-wave rectified cross-correlation function of call and echo [abstract].
  - Simmons, Ferragamo, Moss, Stevenson, Altes 1990 [26717], E. fuscus, n not in abstract;
    fine acuity about 10 ns, 40 ns at an echo detectability index of 36 dB; a 180-degree phase
    shift of one echo shifts the curve, and curve peaks move with echo amplitude by the amount
    expected from neural amplitude-latency trading [abstract].
  - Mechanism claimed: timing of neural discharges carries delay, so louder echoes (shorter
    latency) read as nearer. Station not identified.
- Echoes with two closely spaced reflecting points ("glints") are perceived by combining delay and
  spectrum.
  - Simmons, Moss, Ferragamo 1990 [26732], E. fuscus, n not in abstract, electronic two-glint
    versus one-glint targets; errors occur when the simple target sits at the range of either
    glint; amplitude-latency trading measured at 13-18 microseconds per dB from N1 and N4
    auditory evoked potentials; perceived absolute range shifts with amplitude, perceived glint
    separation does not, so separation is taken to be coded by frequency tuning (spectral
    notches) and then converted to a delay estimate [abstract]. The evoked potentials are the
    only physiological measurement in the Simmons papers on this list.
  - AGAINST (time-only account): Schmidt 1988 [27329], species not named in abstract, phantom
    two-plane targets; the very small discriminable time difference, the fall-off at particular
    separations and symmetry in the frequency domain fit a spectral-correlation function, not a
    time-delay account [abstract].
- Echo spectrum alone, with overall intensity equal, supports target discrimination.
  - Simmons et al. 1974 [27936], species and n not in abstract; differences in fine target
    structure smaller than 1 mm detected [abstract]. Station not identified.
- Echo harmonic structure marks an echo as on-axis target or off-axis clutter.
  - Bates, Simmons, Zorikov 2011 [26722], E. fuscus, n not in abstract, psychophysics with
    electronic echoes; the second harmonic is beamed more weakly to the sides, so clutter echoes
    have a weak second harmonic; misaligning first and second harmonic in time degrades delay
    perception and at the same time removes clutter masking; realigning them restores both
    [abstract; the "free" copy is a restricted repository record]. Mechanism proposed: weaker
    harmonic gives a later neural response (amplitude-latency trading), and misaligned responses
    are treated as clutter. Station not identified.
- Doppler shift of the echo carrier is extracted to about 0.1 m/s by long-CF bats and held at a
  preferred frequency by changing the emitted frequency.
  - Schnitzler 1968 [53068] [title only]: German paper on horseshoe bat calls in different
    orientation situations; a search summary names it as the first description of Doppler
    compensation; not read.
  - Schnitzler 1973 [63203], R. ferrumequinum, n not in abstract, wind tunnel and helium-oxygen
    mixture; echo frequency is held inside a band about 200 Hz wide, centered about 150 Hz above
    the resting frequency; bats lowered emitted frequency to offset ground speed in the tunnel
    and to offset the changed speed of sound in the gas [abstract, relayed from a repository
    record].
  - Simmons 1974 [27918], R. ferrumequinum, n not in abstract, electronic target simulator; bat
    shifts emitted CF to return echo CF to about 83 kHz; detects simulated velocity changes of
    0.1 m/s (theoretical limit 0.05-0.1 m/s) [abstract].
  - Station: not on this list. The cochlear and central basis is in other library papers
    (Suga, Simmons, Jen 1975 [9788]; Metzner 1989 [25698]) not assigned here.
- Echo amplitude is not read directly: it is stabilized before it reaches the cochlea (see Q3).
- Flutter and echo direction: no paper on this list tests them.
- Neural stations:
  - Grinnell 1963 [53099] [title only]: evoked-potential study of intensity and frequency
    parameters of bat hearing; the open copy is scanned page images with no text layer.
  - Suga 1973 [65646] [title only]: book chapter on feature extraction in the bat auditory
    system; not obtainable.
  - Diebold et al. 2024 [26645], E. fuscus, adults, n = 4 with inhibitory DREADDs in excitatory
    inferior colliculus (IC) neurons plus 2 sham, free flight through 1 of 3 windows in a curtain
    under red light [full text: introduction, results, discussion; methods section not read].
    Silencing raised auditory brainstem response thresholds by a mean 11 dB (+4-7 dB below 16 kHz,
    +6-20 dB at 16 kHz and above; +20 dB at 78 kHz), cut wave 5 amplitude by 0.67 microvolt
    (p = 0.024), dropped success from 55.0% (baseline) and 60.5% (saline) to 37.0%, and raised
    curtain contacts from 11.7% (saline) to 41.4%. This is causal evidence that the IC is on the
    path that echo-guided steering uses; it does not show which echo feature the IC extracts, and
    hearing was reduced, not removed.

### Q2. Which specializations exaggerate general mammalian mechanisms

- No paper on this list compares bats with non-echolocators directly. What the list offers:
  - Amplitude-latency trading (13-18 microseconds per dB; Simmons, Moss, Ferragamo 1990 [26732]
    [abstract]) is an ordinary property of auditory neurons that bats' range images inherit.
  - Gain control around the animal's own sound is attributed to middle-ear muscle contraction in
    the bat (Kick and Simmons 1984 [26719] [abstract]) and to forward masking plus active control
    in the whale (Nachtigall and Supin 2008 [26303]); both are general mammalian mechanisms put
    to a sonar use.
  - Unspecialized human hearing supports crude echo use (Rice 1967 [52998] [abstract]; Kolarik
    et al. 2014 [26168] [abstract]), which argues that echo perception itself needs no dedicated
    organ.
  - Diebold et al. 2024 [26645] state in their introduction that, apart from an enlarged IC,
    bats have a standard mammalian auditory system; this is their framing, not their data.

### Q3. Adjusting calls, timing, beam, head, ears and hearing sensitivity

- Flying bats avoid obstacles by hearing echoes of their own calls.
  - Griffin and Galambos 1941 [53164] [title only]; a search summary of a historical article
    says deafened or gagged bats collided with obstacles; numbers not read.
  - Dijkgraaf 1946 [53096] [title only] (German, "the sensory world of bats").
  - Moehres 1953 [53097] [title only] (German, ultrasonic orientation of horseshoe bats).
- Call timing follows the stage of pursuit.
  - Griffin, Webster, Michael 1960 [53098], Myotis lucifugus (also M. subulatus leibii, E.
    fuscus), wild-caught adults, flight room [partial text: pages 141 and 144 only]. M.
    lucifugus inter-pulse intervals: search 50-100 ms or more, approach 50-10 ms, terminal buzz
    4-7 ms. E. fuscus cruises at 4-5 pulses per second (200 ms gaps) and buzzes at 5 ms gaps.
    Catch rates up to 9.5 mosquitoes per minute and sustained 20 fruit flies per minute, two
    within one second. Four bats (TR, S, B, TL) caught fruit flies at once on first exposure.
    The introduction states that masking with low- and high-frequency noise shows Drosophila
    are intercepted by echolocation; those result pages were not in the copy.
- Echo level at the ear is held roughly constant during approach by two linked adjustments.
  - Kick and Simmons 1984 [26719], E. fuscus, n not in abstract, two-choice echo detection;
    threshold 36 dB SPL peak-to-peak at 1.0 ms delay (17 cm) and 8 dB SPL at 6.4 ms (1.1 m),
    about 11 dB per halving of range, against a 12 dB per halving rise in echo level from a
    small target; attributed to middle-ear muscle contraction timed to the call; the bat also
    aims its head at the target [abstract; publisher copy refused, repository copy is scanned].
    Whether the muscle contraction was measured in this study could not be determined.
  - Hartley 1992 [26729], E. fuscus (and Noctilio leporinus), n not in abstract, bats tracking
    an approaching microphone; emitted level falls 6 dB per halving of range, so echo level
    rises 6 dB per halving, which a hearing gain change of 6-7 dB per halving cancels; pulse
    and echo overlap heavily during the terminal buzz [abstract].
- Clutter: bats give up delay acuity to escape masking by off-axis echoes (Bates et al. 2011
  [26722], above).
- Emitted frequency is servo-controlled on echo frequency in long-CF bats (Schnitzler 1973
  [63203]; Simmons 1974 [27918], above).
- When central hearing is weakened, call and flight adjustments appear at once and do not change
  with practice.
  - Diebold et al. 2024 [26645] [full text as above]: under IC silencing, call rate rose from
    22.2 to 24.7 Hz (p = 0.00011), call duration from 2.1 to 2.3 ms, bandwidth from 29.4 to
    30.6 kHz (p = 0.015); bats flew lower and closer to the walls; laps before crossing fell
    from 0.95 to 0.375; speed unchanged. No measure differed between first and last silencing
    session over 12 sessions in about a month, and success under silencing never recovered.
- Other bats (jamming) and ear movements: not covered by this list.

### Q4. Toothed whale reception and echo hearing; marine mammal audiograms

- A false killer whale hears its own loud click and the much weaker echo at similar neural
  response size, and holds echo response nearly constant across target distance and size.
  - Nachtigall and Supin 2008 [26303], Pseudorca crassidens, one animal, over 20 years old,
    523 kg, suction-cup scalp electrodes, brainstem evoked potentials time-locked to each
    outgoing click during a target-present/absent task (97% correct; 147 present, 70 absent
    trials); a short account of the authors' experiments of 2003-2006 [full text via extractor].
    Findings: evoked responses to click and echo of comparable amplitude although the click was
    estimated (not measured) about 40 dB stronger; echo response unchanged between targets at
    1 m and 8 m, a 36 dB difference in echo level; thresholds for the whale's own clicks almost
    40 dB poorer than for the same clicks played from in front; with no target the whale heard
    its own clicks about 15 dB better; response to the outgoing click about 1.2 microvolt for
    the smallest targets against 0.4 for the largest (target strengths -22 to -44 dB at 1.5, 3
    and 6 m). Mechanism offered: recovery from forward masking by the outgoing click over
    milliseconds offsets echo loss with distance, plus an active change of sensitivity with
    task difficulty; head anatomy may shield the ears. No time course or per-doubling figure is
    given; the paper's text and figure disagree on the playback distance (2 m versus 3 m).
- Sound reception path, echo resolution, and audiograms in air and water across marine
  mammals: no paper on this list.

### Q5. Development in pups and calves; experience, deafening, isolation

- Hearing and sonar calls are absent at birth in the pallid bat and arrive after the first week.
  - Brown 1976 [57715], Antrozous pallidus, birth to weaning, n not given [abstract of a meeting
    paper]: neither hearing nor emission of ultrasound at birth, none before at least 1 week;
    flight at 4 weeks, nursing to 7 weeks. Category (c), with younger ages tested and negative.
  - Ruebsamen 1988 [63343] [title only] (book chapter). The companion journal paper, Ruebsamen
    1987 [26772], Rhinolophus rouxi [abstract; not on this list], reports no midbrain evoked
    potentials in week 1, broad tuning (15-45 kHz) in week 2, and in week 3 a sharply tuned
    filter at 57-60 kHz appearing in the same individuals that first emit CF calls, the two then
    rising together to the adult 73-78 kHz by week 5.
- Whether the first flights already show adult-like call adjustment is disputed.
  - Brown 1976 [57715] [abstract]: naive pallid bats approaching an obstacle do NOT raise pulse
    rate; the rise appears "after some experience"; bats reared where their echoes were
    distorted or attenuated show deficits in obstacle avoidance.
  - AGAINST: Gould, Cooley, Barnick 1981 [35035], species not named in abstract, 25-29 days old,
    first and later flights [abstract]: pulse rate rises just before obstacles even on the first
    flight, performance is above chance, the rise begins at about half the adult distance, and
    the ability "seems to be resistant to environmental manipulation during the preweaning
    period".
- The link between echo delay and distance is not recalibrated by rearing or by adult exposure.
  - Amichai and Yovel 2021 [26777], Pipistrellus kuhlii [full text via extractor]. Pups born in
    captivity (18 born, 11 tested): 5 reared from birth for more than 9 weeks in helium-oxygen
    (speed of sound +15%) and 6 reared in air; each tested 5-7 days in its rearing gas and 5-7
    days in the other, flying 130 cm to a landing target. Both groups shortened call intervals
    in helium-oxygen as if the target were nearer (gas effect p < 0.001; rearing group p = 0.62;
    interaction p = 0.26; size of response equal, p = 0.65). Adults (8 completed): +27% and +10%
    speed of sound gave the same shift; landing success 3% and about 51% against 100% in air;
    no trend across days (first three versus last three flights p = 0.47 and 0.33). Category:
    experience altered from birth, not removed; pups heard and called throughout. Seven of the
    18 pups are not accounted for.
  - Station: not tested here. Koessl et al. 2012 [14791] [abstract; not on this list] report
    delay-tuned neurons in dorsal auditory cortex in the first postnatal week, before
    echolocation and flight.
- A smooth horizontal surface is treated as water by juveniles that have never met water.
  - Greif and Siemers 2010 [26798] [full text]. Adults: 4 species, n = 6 each, wild-caught; all
    24 tried to drink from smooth metal, plastic and wood plates (1.2 x 2 m) and never from
    textured ones; attempts on metal in 10 min were 104 (Miniopterus schreibersii), 95 (Myotis
    daubentonii), 47 (M. myotis), 43 (R. ferrumequinum); 11 more species, one bat each, did the
    same; in total darkness attempts rose from 104 to 166 (p = 0.0325); bats kept trying with
    the plate on a table they could fly under. Juveniles: Myotis emarginatus, n = 6, caught in
    the cave with their mothers before they could fly, given flight practice in an empty room;
    5 of 6 tried to drink from the smooth plate (mean 18 attempts), none from the textured; the
    sixth also refused real water. Cue: a mirror-like surface returns one echo from straight
    below and none from ahead. These juveniles had weeks of hearing and of their own echoes;
    only water was new. Age at test not given. Station not tested.
- Dolphin calves, deafening and isolation: no paper on this list. (Ruebsamen and Schaefer 1990
  [26742] [abstract; not on this list]: deafening R. rouxi at 3-5 weeks shifted call CF by +4
  to -14 kHz, while disrupting the calls left development of the midbrain frequency map
  unchanged.)

### Q6. Oilbirds, swiftlets, shrews, tenrecs, rodents

- Gould, Negus, Novick 1964 [27843] [title only]. Search summaries say later reviews treat it as
  evidence for a rudimentary form in shrews, and that a 2008 study of water shrews found no
  such ability. Nothing else on this list addresses the question.

### Q7. Human echolocation

- Hearing, not skin sensation on the face, carries the "obstacle sense" of the blind.
  - Supa, Cotzin, Dallenbach 1944 [52997] [title only]. A search summary of later reviews says
    blind and blindfolded sighted walkers who stopped 1-2 m short of a large panel collided with
    it when hearing was strongly attenuated, although subjects had reported feeling pressure on
    the face. Numbers not read; the only open copy found is scanned images.
  - Cotzin and Dallenbach 1950 [27891] [title only]: tests the roles of pitch and loudness.
  - Kellogg 1962 [53365] [abstract, relayed by a search snippet]: 2 blind and 2 sighted
    controls using self-made sounds; the snippet's threshold figure could not be checked.
- Rice 1967 [52998], blind and sighted adults, n not in abstract [abstract]: detection of target
  presence, detection with one ear, simple shape discrimination and localization; no numbers.
- Kolarik, Cirstea, Pardhan, Moore 2014 [26168] [abstract; review; publisher page refused]:
  some blind people judge position, size, distance, shape and material from echoes; sighted
  people after training reach comparable but typically somewhat poorer performance; benefit of
  training for the recently blind "requires further study".
- Speed of training, ages, and brain areas: not answerable from what could be read on this list.

### Q8. Gleaning bats and prey-generated sounds

- Not covered. Griffin, Webster, Michael 1960 [53098] [partial text] concede in the introduction
  that some bats respond to the sounds of buzzing insects, citing earlier observers.

## 2. Conflicts

- Time or spectrum for fine target structure. Simmons 1979 [27914] and Simmons et al. 1990
  [26717] argue for time-domain coding down to 10 ns; Schmidt 1988 [27329] argues for a spectral
  basis. Simmons, Moss, Ferragamo 1990 [26732] offer a merger: delay from spike timing, glint
  separation from spectral notches converted to delay. Best explanation: different tasks expose
  different cues, and overlapping echoes always carry both. Nothing here settles it, and no
  recording on this list shows either code.
- Gain-control slope. Kick and Simmons 1984 [26719] give about 11 dB per halving of range for the
  hearing side alone; Hartley 1992 [26729] gives 6-7 dB for hearing plus 6 dB from the bat
  lowering its call. Likely explanation: the stationary bats of 1984 did not lower call level, so
  the two sums agree at about 12 dB; this cannot be confirmed from abstracts.
- Gain-control mechanism. Middle-ear muscles in the bat (inferred), forward masking plus active
  control in the whale (inferred from evoked potentials in one animal). Not a contradiction, but
  neither mechanism was isolated.
- First-flight call adjustment. Brown 1976 [57715] (absent until experienced; distorted-echo
  rearing harms) against Gould et al. 1981 [35035] (present on first flight; rearing
  manipulation has no effect). Possible reasons: different species, different manipulations,
  and Gould's young bats respond at half the adult distance, which a coarse test could score as
  absent. Unresolved; Amichai and Yovel 2021 [26777] side with a fixed delay reference.
- Speed of sound. Schnitzler 1973 [63203]: horseshoe bats compensate in helium-oxygen. Amichai
  and Yovel 2021 [26777]: pipistrelles do not. Not a real conflict: the first is a closed loop
  on echo frequency, which corrects itself; the second is a fixed delay-to-action mapping with
  no error signal the bat uses.

## 3. Weak points

- Whale gain control rests on one animal, with estimated (not measured) click-echo level
  difference.
- Diebold et al. 2024: n = 4 plus 2 sham; most tests return p = 0.0455, the smallest value a
  Friedman test on 4 animals can give; only an 11 dB threshold shift; anesthetized thresholds.
- Amichai and Yovel 2021: 5 and 6 pups; 7 pups unexplained; call duration not comparable in
  pups; kinematics from 2 bats.
- Greif and Siemers 2010: "innate" means no water experience, not no echo experience; 6
  juveniles of one species; 19 bats excluded for not flying; 11 species with one bat each.
- Griffin et al. 1960: over 90% of bats never hunted and were released; data are from the best
  few.
- All Simmons-laboratory psychophysics reaches this note as abstracts with no n; the 10 ns
  figure comes from one laboratory.
- Brown 1976 is a meeting abstract with no numbers.
- Ten classics (1941-1973) and the Ruebsamen chapter were read as titles only.

## 4. Not in the library

Checked against this topic's kept papers by title search and not found:
- Worchel and Dallenbach 1947, "Facial vision": perception of obstacles by the deaf-blind, Am J
  Psychol 60:502-553 (DOI not verified).
- Rice and Feinstein 1965, Sonar system of the blind: size discrimination, Science
  148:1107-1108 (DOI not verified).
- Catania, Hare, Campbell 2008, Water shrews detect movement, shape, and smell to find prey
  underwater, PMID 18184804 (the negative shrew result).
- Beedholm and Mohl 1998, Bat sonar: an alternative interpretation of the 10-ns jitter result,
  J Comp Physiol A 182:259-266 (recalled from memory, not read; DOI not verified).
Not checked for presence:
- Schuller, Beuter, Schnitzler 1974, Response to frequency shifted artificial echoes in the bat
  Rhinolophus ferrumequinum, DOI 10.1007/BF00696191 (as listed by a search result).
- Hartley 1992, Stabilization of perceived echo amplitudes in echolocating bats. I (the
  companion to [26729]).

## 5. Left out

None of the 32 IDs was judged irrelevant. Read as title only, so contributing no checked
finding: [53164], [52997], [53096], [27891], [53097], [53099], [27843], [53068], [65646],
[63343]. The other 22 IDs each carry at least one finding in section 1.
