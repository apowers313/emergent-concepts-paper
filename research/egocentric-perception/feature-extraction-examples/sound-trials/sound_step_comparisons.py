"""A trial, not part of the page: the same step-by-step comparison for voices and for sounds that are not voices.

For every sound, seven clips, and nine for a voice.  Each takes one more thing away from the recording, or
changes one thing:
  1  recorded
  2  through the ear and back             split into the ear's 40 channels (100 to 6,500 Hz) and put together again
  3  only what sources hold               the same, keeping only the parts that some source holds
  4  tone or noise                        the sound's own fine detail replaced by a tone at the Pitch or by noise, with
                                          the level of each of the 40 channels and the Pitch read every 20 ms
  4b voices only: pitch followed closely  as 4, with the pitch read at every 5 ms step from the 40 ms around it
  5  levels in 18 bands                   as 4, with the levels in the 18 bands: every reading as the extractors emit it
  6  each Feature's events                every Feature as holds and moves within its tolerance: as on the page
  6b each Pitch move played as a slide    as 6, but a move of the Pitch is played as a slide, not as steps of 20 ms
  6c voices only: pitch followed closely  as 6b, with the Pitch events made from the pitch that was followed closely

The pitch followed closely is the reading of the voice trial (sound-trials/close_pitch_trial.py): one pitch for the whole
recording, between 60 and 400 Hz.  It is a stand-in written for voices, not an extractor: it cannot tell two
sources apart, and on the made-up whistle it reads a pitch of 305 to 365 Hz that is not there.  Read source by
source, or up to 1,300 Hz, it gives a tone to the noise of an "s" or a "sh" (general_pitch_check.py(a one-off check, not kept in the repository).

Run from the page folder:
  python3 sound-trials/sound_step_comparisons.py make     the clips, and sound-trials/sound_step_comparisons.json
  python3 sound-trials/sound_step_comparisons.py page     sound-step-comparisons.html from that file
"""
import copy
import html
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
from close_pitch_trial import HOP, close_pitch, with_pitch
from quality_steps import by_channel, distance

FS = 16000
TD0 = M.TD_SPAN_US
RESULTS = os.path.join(os.path.dirname(os.path.realpath(__file__)), "sound_step_comparisons.json")
SOUNDS = [   # file name part, kind, key, what it is
    ("made-up-hum", "simple", "hum", "A made-up hum: 200 Hz with overtones, steady for 1.9 s"),
    ("made-up-whistle", "simple", "whistle", "A made-up whistle: one pure tone sliding up from 1,500 to 3,000 Hz in a quarter of a second"),
    ("made-up-hiss", "simple", "hiss", "A made-up hiss: noise between 3,000 and 6,000 Hz that swells four times a second"),
    ("made-up-knocks", "simple", "knocks", "Four made-up knocks: 0.4 s apart"),
    ("forest-with-birds", "real", "birds", "A forest: birds, distant dogs"),
    ("rain-on-a-roof", "real", "rain", "Rain on a roof: a house in the woods"),
    ("workshop", "real", "workshop", "A workshop: electric planing, sawing, drilling, sanding, hammering"),
    ("stairwell", "real", "hallway", "A stairwell: walking in, footsteps and doors"),
    ("kitchen-dishes", "real", "kitchen", "A kitchen: dishes being sorted and cleaned"),
    ("city-street", "real", "street", "A city street at night: traffic jam, music from cars, a siren"),
    ("forest-with-birds-from-switch-on", "real-on", "birds", "A forest"),
    ("rain-on-a-roof-from-switch-on", "real-on", "rain", "Rain on a roof"),
    ("workshop-from-switch-on", "real-on", "workshop", "A workshop"),
    ("stairwell-from-switch-on", "real-on", "hallway", "A stairwell"),
    ("kitchen-dishes-from-switch-on", "real-on", "kitchen", "A kitchen"),
    ("city-street-from-switch-on", "real-on", "street", "A city street at night"),
    ("woman-sentence-1", "voice", ("slt", 1), "The woman's first sentence"),
    ("man-sentence-3", "voice", ("bdl", 3), "The man's third sentence"),
]
STEPS = [   # file name part, short name, how it is made
    ("1-recorded", "1. Recorded", "The two-microphone recording."),
    ("2-through-the-ear-and-back", "2. Through the ear and back",
     "The recording split into the simulated ear's 40 channels, 100 to 6,500 Hz, and put together again. Nothing else is taken away."),
    ("3-only-what-sources-hold", "3. Only what sources hold",
     "As 2, keeping only the parts of the recording that some source holds. The rest is silent."),
    ("4-tone-or-noise", "4. Tone or noise",
     "The recorded wave is thrown away. Each source is made again from a tone at its Pitch, or from noise where it has no Pitch, "
     "with the level of each of the 40 channels and the Pitch read every 20 ms."),
    ("4b-with-the-pitch-followed-closely", "4b. Tone or noise, pitch followed closely",
     "Voices only. As 4, but the pitch is read at every 5 ms step from the 40 ms around it."),
    ("5-levels-in-18-bands", "5. Levels in 18 bands",
     "As 4, with the levels in the 18 bands instead of the 40 channels: every reading as the extractors emit it."),
    ("6-each-features-events", "6. Each Feature's events",
     "Every Feature as its own holds and moves, within its tolerance. This is what the feature extractor page plays."),
    ("6b-with-each-pitch-move-played-as-a-slide", "6b. Events, Pitch moves played as slides",
     "As 6, but a move of the Pitch is played as a slide from its first value to its last. In 6 it is played as steps of 20 ms."),
    ("6c-with-the-pitch-followed-closely", "6c. Events, pitch followed closely",
     "Voices only. As 6b, with the Pitch events made from the pitch that was followed closely."),
]
SLIDE, EVENTS = "6b-with-each-pitch-move-played-as-a-slide", "6-each-features-events"
TRIALS = [   # made by sound-trials/two_trials_for_named_losses.py for the real places heard from switch-on: file name part, short name, how, shown after
    ("5b-with-the-peak-played-as-a-tone", "5b. Trial: as 5, with the Peak played as a tone",
     "Real places heard from switch-on only. As 5, but where a reading has a Peak and no Pitch, the Peak's band is made from a tone at the "
     "Peak and not from noise. The Peak is the frequency that stands out most from its neighbors; clips 4 to 6 do not use it.",
     "5-levels-in-18-bands"),
    ("5c-with-a-tone-read-in-each-band", "5c. Trial: as 5, with a Tone read in each band",
     "As 5, with one more reading for each band, its Tone: the frequency of the strongest steady tone in the band, emitted only where that "
     "tone holds at least half of the band's power, and with it the share of the band's power that it holds. That share of the band is made "
     "from a tone at that frequency and the rest stays noise. A narrow band is heard for longer before its Tone is read: 20 ms at 5,000 Hz, "
     "60 ms at 1,800 Hz, half a second at 220 Hz. Second version, after the first made the voices raspy: a reading with a Pitch has no "
     "separate Tones, because its tones are the Pitch's overtones; and a Pitch under 100 Hz can now be read, by looking for a period longer "
     "than 10 ms in the last 40 ms.", "5-levels-in-18-bands"),
    ("7-events-with-each-band-judged-on-its-own", "7. Trial: as 6, with each band judged on its own",
     "Real places heard from switch-on only. In 6 a reading is left out of every Feature's events when a later sound lies over any part of "
     "the source. Here a band is left out only where the later sound lies over that band.", SLIDE),
    ("8-events-with-a-tone-read-in-each-band", "8. Trial: events, with a Tone read in each band",
     "Every Feature as its own holds and moves, the Tone of each band among them. For the real places heard from switch-on each band is "
     "judged on its own, as in 7; for the other sounds it is as 6b. Third version: a move of the Pitch is now played as a slide, as in "
     "6b. In the first two versions it was played as steps of 20 ms, which made the voices raspy.", SLIDE),
    ("9-events-with-the-pitch-read-over-four-of-its-periods", "9. Trial: as 8, with the Pitch read over four of its own periods",
     "As 8, with a new reading of the Pitch (sound-trials/pitch_over_its_own_periods.py). In clips 4 to 8 the Pitch is read once every 20 ms from "
     "those 20 ms, whatever its period: two periods of a low voice, twenty of a 1,000 Hz tone, and no note under 100 Hz. Here the Pitch is "
     "read at every 5 ms step, and every period is tried over four of itself: 40 ms for a 100 Hz voice, 4 ms for a 1,000 Hz tone. The "
     "simulated ear also holds low sounds back longer than high ones, 15 ms at 100 Hz and 2 ms at 2,000 Hz, so the Pitch came out about "
     "10 ms late against the levels. Here every channel is first moved back by its own time.", SLIDE),
    ("10-as-9-with-less-noise-in-the-voiced-sound", "10. Trial: as 9, with less noise in the voiced sound",
     "Voices only (sound-trials/what_makes_the_voices_raspy.py). As 9, with three faults fixed. One: an event holds a Feature's first value for as "
     "long as later readings stay within its tolerance. For the share of each band that follows the Pitch the tolerance was three tenths, "
     "and the first reading of a voice is low, so up to three tenths of a band stayed noise for as long as the event lasted. The tolerance "
     "is now one tenth. Two: the generator made the share that does not follow the Pitch from steady noise, on top of a tone that already "
     "changes from one period to the next as a voice does. It now reads its own result with the same extractor, as it already does for "
     "levels, and sets the mix so that the share comes back as called for. Three: a Pitch that stood more than 20% away from both its "
     "neighbors for a single 5 ms step is given their value.", SLIDE),
    ("10b-a-test-as-10-with-no-noise-at-all-in-voiced-sound", "10b. A test, not a proposal: as 10, with no noise at all in voiced sound",
     "Voices only. Every band of a reading with a Pitch is made wholly from the tone. If 10 still sounds raspy and this does not, the "
     "rasp is noise that 10 still holds. If this sounds raspy too, the rasp is not noise.", SLIDE),
    ("11-as-10-with-levels-at-every-step-where-there-is-no-pitch", "11. Trial: as 10, with fast sounds and trailing sounds kept",
     "For every sound (sound-trials/levels_at_every_step.py); for the sounds that have no clip 10, the changes of clip 10 are in it too. Three "
     "changes. One: where a source has no Pitch, the level of each band is read at every 5 ms step and not once every 20 ms, over a "
     "stretch that fits the band: 5 ms above 800 Hz, 10 ms down to 400 Hz, 20 ms below 250 Hz. Where a source has a Pitch its levels are "
     "still read over 20 ms, because a level read faster than a voice's own period follows the pulses of the voice and not the voice. "
     "Two: a source's tone is kept running, unheard, through gaps of up to 30 ms, so that the sound does not dip while the tone starts "
     "up again. Three: a source goes on for as long as audible sound continues at its place, so that a soft sound that trails a loud "
     "one is no longer dropped.", SLIDE),
]


def one_value(recs):
    """Readings whose Pitch is given step by step, with the value at the reading's first step instead."""
    for r in recs:
        if "pitch" in r["channels"]:
            r["channels"]["pitch"] = round(float(np.atleast_1d(r["channels"]["pitch"])[0]), 1)
    return recs


def sliding(fe, steps):
    """As A.rebuilt, but the Pitch is taken from its items at every 5 ms step, so that a move is a slide."""
    out = A.rebuilt(fe)
    items, recs = fe["features"].get("pitch", []), out["stretches"]
    for i, r in enumerate(recs):
        ch = r["channels"]
        if "pitch" in ch:
            s0 = int(round(r["time"] / A.STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else out["stop"]) / A.STEP)), steps)
            ch["pitch"] = np.array([A.value_at(items, s * A.STEP, True) or ch["pitch"] for s in range(s0, s1)])
    return out


def pitch_by_step(found, steps):
    f0 = np.zeros(steps)
    for src in found:
        recs = src["stretches"]
        for i, r in enumerate(recs):
            s0 = int(round(r["time"] / A.STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else src["stop"]) / A.STEP)), steps)
            if "pitch" in r["channels"] and s1 > s0:
                f0[s0:s1] = r["channels"]["pitch"]
    return f0


def one(job):
    name, kind, key, title = job
    real = kind in ("real", "real-on")
    M.TD_SPAN_US = 800.0 if real else TD0               # the spacing of the microphones of a real recording is unknown, so look further
    lead = 0
    if kind == "voice":
        x, _ = T.sentence(*key)
        lr, _ = T.mics([(x, 0.0, 1.5)])
        H = A.hear(lr)
    elif kind == "simple":
        lr = M.scene(only=[key])
        H = A.hear(lr)
    else:
        lr, _ = T.read_wav(os.path.join(M.SND, "real-%s.wav" % key))
        lr = lr * 10 ** ((70.0 - np.percentile(M.picture(M.listen(lr)[1]), 95)) / 20)       # a microphone gain, as on the page
        if kind == "real":                              # as on the page: sound already going on when the recording begins has no start
            H = A.hear(lr, run_in=1.0)
        else:                                           # the ear is switched on in silence 0.2 s before: all that sounds at first starts then
            lead = int(0.2 * FS)
            lr = np.concatenate([0.001 * np.random.default_rng(42).standard_normal((2, lead)), lr], 1)
            H = A.hear(lr)
    use = A.OWN_MOVES if not real else tuple(k for k in A.OWN_MOVES if k not in ("direction", "direction_by_band"))
    dur, steps = lr.shape[1] / FS, lr.shape[1] // HOP
    S = A.follow(H)
    whole = H.P.mean(0)
    owned = sum(src["power"].mean(0) for src in H.sources) if H.sources else np.zeros_like(whole)
    chan = by_channel(H, S)
    F = [A.feature_events(s) for s in S]
    gen = lambda found: A.generate(found, dur, use)
    clips = {"1-recorded": lr,
             "2-through-the-ear-and-back": M.cut_out(H, np.ones_like(whole)),
             "3-only-what-sources-hold": M.cut_out(H, np.clip(owned / (whole + 1e-12), 0, 1)),
             "4-tone-or-noise": gen(chan),
             "5-levels-in-18-bands": gen([{"stretches": copy.deepcopy(s["stretches"]), "stop": s["stop"]} for s in S]),
             EVENTS: gen([A.rebuilt(f) for f in F]),
             SLIDE: gen([sliding(f, steps) for f in F])}
    read = pitch_by_step(chan, steps)
    events = sum(sum(A.count_events(f).values()) for f in F)
    out = {"name": name, "kind": kind, "title": title, "seconds": round(dur - lead / FS, 1), "sources": len(S),
           "share_of_power_sources_hold": round(float(owned.sum() / whole.sum()), 2),
           "share_of_time_some_source_sounds": round(float(np.any([src["own"].any(0) for src in H.sources], 0).mean()), 2) if H.sources else 0.0,
           "readings": sum(len(s["stretches"]) for s in S),
           "readings_with_pitch": sum("pitch" in r["channels"] for s in S for r in s["stretches"]),
           "pitch_range_hz": [round(float(read[read > 0].min())), round(float(read[read > 0].max()))] if (read > 0).any() else None,
           "events": events, "events_a_second": round(events / (dur - lead / FS))}
    if kind == "voice":                                 # the pitch followed closely is a stand-in made for voices: see the top of this file
        careful = close_pitch(lr.mean(0))
        S_close = [dict(s, stretches=one_value(c["stretches"])) for s, c in zip(S, with_pitch(S, careful))]
        clips["4b-with-the-pitch-followed-closely"] = gen(with_pitch(chan, careful))
        clips["6c-with-the-pitch-followed-closely"] = gen([sliding(A.feature_events(s), steps) for s in S_close])
        out["readings_with_pitch_followed_closely"] = sum("pitch" in r["channels"] for s in S_close for r in s["stretches"])
        out["pitch_followed_closely_range_hz"] = [round(float(careful[careful > 0].min())), round(float(careful[careful > 0].max()))]
    clips = {k: y[:, lead:] for k, y in clips.items()}                       # without the silence in front
    lr = lr[:, lead:]
    scale = 1.0 / max(1.0, max(np.abs(y).max() for y in clips.values()))     # one gain for all of a sound's clips, so that their levels can be compared
    P = T.cell_power(lr)
    rows = []
    for label, _, _ in STEPS:
        if label not in clips:
            continue
        y = clips[label]
        M.write_wav("trial-steps-%s-%s.wav" % (name, label), y * scale)
        Q = T.cell_power(y)
        m = min(P.shape[1], Q.shape[1])
        rows.append({"step": label, "from_recording_db": round(distance(P[:, :m], Q[:, :m], 4), 1),
                     "level_db": round(float(10 * np.log10(((y.mean(0) ** 2).mean() + 1e-30) / (lr.mean(0) ** 2).mean())), 1),
                     "peak": round(float(np.abs(y).max()), 2)})
    unmoved = np.abs(clips[SLIDE] - clips[EVENTS]).max() <= 1e-6 * max(np.abs(clips[EVENTS]).max(), 1e-12)
    out.update(common_gain=round(float(scale), 3), clips=rows, same_as={SLIDE: EVENTS} if unmoved else {})
    return out


def make():
    with Pool(len(SOUNDS)) as pool:
        res = pool.map(one, SOUNDS, chunksize=1)
    json.dump(res, open(RESULTS, "w"), indent=1)
    for r in res:
        print("\n%s  (%s s; %d sources holding %.0f%% of the power, sounding %.0f%% of the time; %d readings, Pitch in %d %s; %d events; gain %s; same as %s)"
              % (r["name"], r["seconds"], r["sources"], 100 * r["share_of_power_sources_hold"], 100 * r["share_of_time_some_source_sounds"],
                 r["readings"], r["readings_with_pitch"], r["pitch_range_hz"], r["events"], r["common_gain"], r["same_as"]))
        if "readings_with_pitch_followed_closely" in r:
            print("  with the pitch followed closely: Pitch in %d readings, %s" % (r["readings_with_pitch_followed_closely"], r["pitch_followed_closely_range_hz"]))
        for c in r["clips"]:
            print("  %-44s from recording %5.1f dB   level %+7.1f dB   peak %.2f" % (c["step"], c["from_recording_db"], c["level_db"], c["peak"]))


def page():
    res = json.load(open(RESULTS))
    e = html.escape
    short = {label: name for label, name, _ in STEPS}
    out = ["""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Step-by-step sound comparisons</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { font: 16px/1.5 system-ui, sans-serif; max-width: 60rem; margin: 2rem auto; padding: 0 1rem; color: #1a1a1a; }
h1 { font-size: 1.6rem; } h3 { font-size: 1.02rem; margin: 1.4rem 0 0.2rem; } h2 { font-size: 1.2rem; margin-top: 2.5rem; border-top: 1px solid #ccc; padding-top: 1rem; }
table { border-collapse: collapse; width: 100%; } td, th { padding: 0.35rem 0.6rem; vertical-align: middle; text-align: left; border-bottom: 1px solid #e4e4e4; }
audio { width: 19rem; height: 2.2rem; } .facts { color: #333; } .first td { background: #f3f7ff; } .trial td { background: #f2fbf0; } .none { color: #666; font-size: 0.9rem; }
.facts-table td:first-child { white-space: nowrap; } .clips td:first-child { width: 26rem; } .note { background: #fff8e0; padding: 0.6rem 0.9rem; border-left: 4px solid #e0b000; } td.n, th.n { text-align: right; }
</style></head><body>
<h1>Step-by-step sound comparisons</h1>
<p>Twelve sounds: four simple made-up ones, six recordings of real places without speech, and the two voices. Each is given in seven
clips, the voices in nine. Clip 1 is the recording. Every later clip takes one more thing away from it, or changes one thing, on the way
to a sound generated from the Features' own events. The clips are a trial and are not part of the feature extractor page.</p>
<p><b>How to listen.</b> For each sound, play clip 1 and then clip 6, which is what the feature extractor page plays now. If clip 6 sounds
wrong, play the clips in order: the first one that sounds wrong names the step where the quality is lost. All clips of one sound share one
gain, so their loudness can be compared.</p>
<p><b>The real places come twice.</b> On the feature extractor page a sound that is already going on when a recording begins has no start,
so no source holds it: steady rain, traffic or machine noise is left out. The second set of clips for each real place hears the same
recording after 0.2 s of silence, as an ear that is switched on at that moment would, so that everything sounding at first starts then.
Nothing else differs.</p>
<p><b>Trial clips, marked green.</b> Clips 5c and 8 test a new reading, the Tone of each band, on every sound: a source has one Pitch,
and without the Tone only tones at multiples of that Pitch are generated as tones, so a dish that rings, two horn notes at once or a
bird's whistle come out as noise. Compare 5c with 5, and 8 with 7 (or with 6 where there is no 7). Two earlier trial clips exist for
the real places heard from switch-on only: 5b plays the Peak as a tone, and 7 makes the events of a source that goes on under later
sounds band by band. Clip 9 is clip 8 with a new reading of the Pitch: compare 9 with 8. Clips 10 and 10b exist for the two voices
only: 10 is clip 9 with less noise in the voiced sound, and 10b is a test with none. Clip 11 is for every sound: it keeps sounds
faster than 20 ms and soft sounds that trail loud ones. Compare 11 with 10 for the voices and with 9 for the other sounds. Clip 11 is
how the feature extractors stand now: the <a href="index.html#hearing">feature extractor page</a> makes its sound the same way.</p>
<p class="note">Clips 4b and 6c exist for the two voices only. The pitch followed closely in them is not a feature extractor. It is a
stand-in written for voices: it reads one pitch for the whole recording at every 5 ms step, from the 40 ms around the step, between 60 and
400 Hz, and it looks at sound before and after each step. It cannot tell two sources apart, it reads nothing above 400 Hz, and when it was
tried up to 1,300 Hz it gave a tone to the noise of an "s" or a "sh".</p>
<h2>The clips</h2><table>"""]
    for _, name, how in STEPS:
        out.append("<tr><td><b>%s</b></td><td>%s</td></tr>" % (e(name), e(how)))
    for _, name, how, _ in TRIALS:
        out.append("<tr><td><b>%s</b></td><td>%s</td></tr>" % (e(name), e(how)))
    out.append("</table>")
    out.append("<p><b>Words that are not the paper's.</b> Source: everything sounding at one place that the extractors keep together. "
               "Reading: one measurement of a Feature, 20 ms long; in clip 9 the Pitch has one every 5 ms. Event: one stretch in which a Feature holds a value or moves between two. "
               "Tolerance: how far a value may drift before a new event is made.</p>")
    out.append("<h2>What the extractors found in each sound</h2>")
    out.append('<table class="facts-table"><tr><th>Sound</th><th class="n">Power under 100 Hz or over 6,500 Hz, which the ear does not take in</th><th class="n">Sources</th>'
               '<th class="n">Share of the power the ear takes in that sources hold</th>'
               '<th class="n">Readings of 20 ms</th><th class="n">Readings with a Pitch</th><th class="n">Events a second</th></tr>')
    by_name = {r["name"]: r for r in res}
    later = lambda r: by_name.get(r["name"] + "-from-switch-on")
    res = [r for r in res if r["kind"] != "real-on"]
    for r in res:
        x = T.read_wav(os.path.join(M.SND, "trial-steps-%s-1-recorded.wav" % r["name"]))[0]
        p, f = (np.abs(np.fft.rfft(x, axis=1)) ** 2).sum(0), np.fft.rfftfreq(x.shape[1], 1 / FS)
        out.append('<tr><td><a href="#%s">%s</a></td><td class="n">%d%%</td><td class="n">%d</td><td class="n">%d%%</td><td class="n">%d</td><td class="n">%d</td><td class="n">%d</td></tr>'
                   % (r["name"], e(r["title"].split(":")[0]), round(100 * p[(f < 100) | (f > 6500)].sum() / p.sum()), r["sources"],
                      round(100 * r["share_of_power_sources_hold"]), r["readings"], r["readings_with_pitch"], r["events_a_second"]))
    out.append("</table>")
    out.append("<p>Where much of the power lies outside the ear's range, clip 2 already lacks it. Where sources hold little of what is left, clip 3 "
               "leaves most of the recording out, and clips 4 to 6 can only be judged against clip 3. A sound that is already going on when a "
               "recording begins has no start, so no source holds it.</p>")
    out.append("<p>In the six real places, clips 4 to 6 put every source in the middle between the two ears: the spacing of those microphones "
               "is not known, so the direction of a source is left out, as on the feature extractor page.</p>")
    out.append("<p>The six real places heard from the moment the ear is switched on:</p>")
    out.append('<table class="facts-table"><tr><th>Sound</th><th class="n">Sources</th><th class="n">Share of the power the ear takes in that sources hold</th>'
               '<th class="n">Readings of 20 ms</th><th class="n">Readings with a Pitch</th><th class="n">Events a second</th></tr>')
    for r in res:
        v = later(r)
        if v:
            out.append('<tr><td><a href="#%s">%s</a></td><td class="n">%d</td><td class="n">%d%%</td><td class="n">%d</td><td class="n">%d</td><td class="n">%d</td></tr>'
                       % (v["name"], e(r["title"].split(":")[0]), v["sources"], round(100 * v["share_of_power_sources_hold"]), v["readings"],
                          v["readings_with_pitch"], v["events_a_second"]))
    out.append("</table>")
    players = 0

    def block(r, skip=()):
        nonlocal players
        lo, hi = r["pitch_range_hz"] or (0, 0)
        pitch = ("a Pitch in %d of them, %s" % (r["readings_with_pitch"], "at %d Hz" % lo if lo == hi else "between %d and %d Hz" % (lo, hi))
                 if r["pitch_range_hz"] else "a Pitch in none of them")
        out.append('<p class="facts">%s s long. The extractors found %d source%s. Together they hold %d%% of the power the ear takes in, and some source is '
                   'sounding %d%% of the time. %d readings of 20 ms, with %s. %d events, %d a second.</p>'
                   % (r["seconds"], r["sources"], "" if r["sources"] == 1 else "s", round(100 * r["share_of_power_sources_hold"]),
                      round(100 * r["share_of_time_some_source_sounds"]), r["readings"], pitch, r["events"], r["events_a_second"]))
        out.append('<table class="clips">')
        for c in r["clips"]:
            label = c["step"]
            if label in skip:
                continue
            if label in r["same_as"]:
                cell = '<span class="none">The same sound as clip %s, sample for sample: no Pitch moved.</span>' % e(short[r["same_as"][label]].split(".")[0])
            else:
                cell = '<audio controls preload="none" src="snd/trial-steps-%s-%s.wav"></audio>' % (r["name"], label)
                players += 1
            out.append('<tr%s><td>%s</td><td>%s</td></tr>' % (' class="first"' if label[0] == "1" else "", e(short[label]), cell))
            for part, name, _, after in TRIALS:
                if after == label and os.path.exists("snd/trial-steps-%s-%s.wav" % (r["name"], part)):
                    out.append('<tr class="trial"><td>%s</td><td><audio controls preload="none" src="snd/trial-steps-%s-%s.wav"></audio></td></tr>' % (e(name), r["name"], part))
                    players += 1
            if label[:2] == "4b":
                out.append('<tr><td>4b as first made. Its pitch had a fault, since fixed: at 9 to 15 steps of 5 ms it came out more than 5 percent off</td>'
                           '<td><audio controls preload="none" src="snd/trial-quality-%s-step-4-with-the-pitch-followed-closely.wav"></audio></td></tr>' % r["name"])
                players += 1
        out.append("</table>")

    for r in res:
        out.append('<h2 id="%s">%s</h2>' % (r["name"], e(r["title"])))
        if later(r):
            out.append("<h3>As on the feature extractor page: sound already going on at the start has no start</h3>")
        block(r)
        if later(r):
            out.append('<h3 id="%s">Heard from the moment the ear is switched on</h3>' % later(r)["name"])
            block(later(r), skip=("1-recorded", "2-through-the-ear-and-back"))
    out.append("</body></html>")
    open("sound-step-comparisons.html", "w").write("\n".join(out) + "\n")
    print("wrote sound-step-comparisons.html with", players, "players")


if __name__ == "__main__":
    {"make": make, "page": page}[sys.argv[1]]()
