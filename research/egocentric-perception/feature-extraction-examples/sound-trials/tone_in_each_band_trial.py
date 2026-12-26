"""A trial, not part of the page: a steady tone read in each band.

A source has one Pitch, and only tones at multiples of it are generated as tones.  A dish that rings, two horn
notes at once, the overtones of a note whose Pitch was read an octave high, a bird's whistle inside a wider
noise: all come out as noise at the right level.  Here every band of a source gets one more reading, its Tone:
the frequency of the strongest steady tone in the band, emitted only where that tone holds at least half of the
band's power.  To tell a tone from noise a band must be heard for longer the narrower it is, so the Tone of a
band is read over the last K / (the band's width) seconds, at least one 20 ms reading and at most T_MAX: 20 ms
at 5,000 Hz, 60 ms at 1,800 Hz, 0.5 s at 220 Hz.  Heard for a shorter time, noise in a band passes for a tone
(with K = 8 a Tone was read in 46% of the rain's band readings; with K = 25 in 2%).  A band the source has not
held for that long has no Tone: a knock is over before its low bands could have one.

With the Tone goes the share of the band's power that it holds (0.5 to 1), as Harmonicity goes with the Pitch.
When sound is generated, that share of a band with a Tone is made from a tone at that frequency and the rest
stays noise, unless the band already follows the source's Pitch (then nothing changes: a voice stays as it was).
Made wholly from the tone, a band lost its noise: most Tones hold 50 to 70% of their band.

Second round, after the author heard the first ("the human voices are starting to sound a bit raspy"; the
stairwell's low note "still missing the fullness"):
  - A stretch can only show a period it holds twice, so a 20 ms reading shows no note under 100 Hz: the stairwell's
    72.5 Hz note came out at 145 Hz.  Here a period longer than 10 ms is looked for in the reading and the 20 ms
    before it (PITCH_BACK), and taken if the sound repeats at it at least as well as at the period found in the
    reading alone.  Every other Pitch is read over 20 ms as before: read over 40 ms throughout, a voice's Pitch
    ran late while it moved (the man's within 3% of the careful reading in 69 of 88 readings, against 79 of 86).
  - A reading with a Pitch has no separate Tones: its tones are the Pitch's overtones.  In the first round a Tone
    was made a tone in a voiced reading wherever the band did not follow the Pitch: a single high overtone of the
    voice, or a low one read late while the voice's pitch moved on.

Third round, after the author heard the second ("voices are still raspy"): the rasp was not the Tone.  Clip 8 played
each move of the Pitch as steps of 20 ms, as clip 6 does, while clip 6b beside it on the page plays a slide.  Read
again in voiced stretches, the clip repeated at the recorded voice's period in 82% (woman) and 70% (man) of them
as steps, 90% and 78% as slides (sound-trials/extraction_or_generation.py slides).  Clip 8 is now made with slides.

Run from the page folder:
  python3 sound-trials/tone_in_each_band_trial.py facts [K] [T_MAX]    how often a Tone is read in each sound, no sound made
  python3 sound-trials/tone_in_each_band_trial.py make                 the clips
"""
import copy
import os
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
from heard_from_switch_on import FS, LEAD, PLACES, heard
from sound_step_comparisons import sliding

SPS, NB = M.SPS, A.N_BANDS
K, T_MAX, SHARE = 25.0, 1.0, 0.5
TD0 = M.TD_SPAN_US
READ, EVENTS = "5c-with-a-tone-read-in-each-band", "8-events-with-a-tone-read-in-each-band"
SOUNDS = {"made-up-hum": ("simple", "hum"), "made-up-whistle": ("simple", "whistle"), "made-up-hiss": ("simple", "hiss"),
          "made-up-knocks": ("simple", "knocks"), "woman-sentence-1": ("voice", ("slt", 1)), "man-sentence-3": ("voice", ("bdl", 3))}
SOUNDS.update({v + "-from-switch-on": ("real-on", k) for k, v in PLACES.items()})

# the Tone of a band is a Feature like the others: followed by ratio, with the Pitch's tolerance
A.TOL["tone"], A.TOL["tone_share"] = A.TOL["pitch"], A.TOL["follows"]
A.PERCENT = A.PERCENT + ("tone",)
_kind_of, _values = A.kind_of, A.values
A.kind_of = lambda name: "tone_share" if name.startswith("tone_share_") else "tone" if name.startswith("tone_") else _kind_of(name)


def values(rec):
    v = _values(rec)
    v.update({"tone_%d" % (b + 1): x for b, x in enumerate(rec["channels"].get("tones", [])) if x is not None})
    v.update({"tone_share_%d" % (b + 1): x for b, x in enumerate(rec["channels"].get("tone_shares", [])) if x is not None})
    return v


A.values = values

PITCH_BACK = 4                # the Pitch is read over the reading and this many 5 ms steps before it
_measure, _repeats, _now = A.measure, A.repeats, {}


def measure(H, src, s0, s1, *a, **k):
    _now.update(src=src, s0=s0, s1=s1)
    return _measure(H, src, s0, s1, *a, **k)


def repeats(H, w, t0, t1, g, **k):
    src, s0, s1 = _now["src"], _now["s0"], _now["s1"]
    sa = max(src["start"], s0 - PITCH_BACK)
    short = _repeats(H, w, t0, t1, g, **k)
    if (t0, t1) == (s0 * SPS, s1 * SPS) and sa < s0:
        long = _repeats(H, w, sa * SPS, t1, np.concatenate([A.gate(src["own"], sa, s0), g], axis=1), **k)
        if 0 < long[0] < FS / ((t1 - t0) // 2) and long[1] >= short[1]:        # a period the reading alone cannot hold twice
            return long
    return short


A.measure, A.repeats = measure, repeats


def stretch_steps(k=None, t_max=None):
    """How many 5 ms steps each band is heard for before its Tone is read."""
    k, t_max = K if k is None else k, T_MAX if t_max is None else t_max
    return np.clip(np.ceil(k / np.diff(A.BAND_EDGES) / A.STEP), A.GRID, int(round(t_max / A.STEP))).astype(int)


def band_tones(H, src, s0, s1, steps):
    """For each band the frequency of its strongest steady tone, or None: and the share of the band's power in it."""
    tone, share = [None] * NB, [None] * NB
    own = src["own"]
    for b in range(NB):
        chans = np.nonzero(A.BAND_OF == b)[0]
        if not own[chans, s0:s1].any():
            continue
        sa = s1 - steps[b]
        if sa < src["start"] or own[chans, sa:s1].any(0).mean() < 0.9:     # not heard for long enough to tell a tone from noise
            continue
        x = H.bands[:, chans, sa * SPS:s1 * SPS] * np.repeat(own[chans, sa:s1], SPS, axis=1)[None]
        n = x.shape[-1]
        nfft = 1 << int(np.ceil(np.log2(4 * n)))
        P = (np.abs(np.fft.rfft(x * np.hanning(n), nfft, axis=-1)) ** 2).sum((0, 1))      # both microphones, all the band's channels
        f = np.fft.rfftfreq(nfft, 1 / FS)
        h = int(round(2 * nfft / n))                   # half the width of one steady tone's line
        lo, hi = int(np.searchsorted(f, A.BAND_EDGES[b])), int(np.searchsorted(f, A.BAND_EDGES[b + 1]))
        k = lo + int(np.argmax(P[lo:hi]))
        if P[k] < P[k - 1] or P[k] < P[k + 1]:         # the strongest line lies in the next band, not in this one
            continue
        share[b] = float(P[max(k - h, 0):k + h + 1].sum() / (P[max(lo - h, 0):hi + h].sum() + 1e-30))
        if share[b] >= SHARE:
            a, m, c = np.log(P[k - 1:k + 2] + 1e-30)
            tone[b] = round(float(f[k] + 0.5 * (a - c) / (a - 2 * m + c + 1e-30) * (f[1] - f[0])), 1)
    return tone, share


def with_tones(H, S, steps=None):
    """The readings of every source, each with the Tone of each of its bands."""
    steps = stretch_steps() if steps is None else steps
    out = []
    for s in S:
        src = H.sources[s["_source"]]
        recs = copy.deepcopy(s["stretches"])
        for r in recs:
            s0 = int(round(r["time"] / A.STEP))
            tones, shares = band_tones(H, src, s0, s0 + int(round(r["_len"] / A.STEP)), steps)
            r["channels"]["tones"] = tones
            r["channels"]["tone_shares"] = [round(v, 2) if t is not None else None for t, v in zip(tones, shares)]
        out.append(dict(s, stretches=recs))
    return out


def uses_tone(ch, b):
    """A band is made from its Tone only in a reading without a Pitch: with one, its tones are the Pitch's overtones."""
    return ch.get("tones", [None] * NB)[b] is not None and ch["bands"][b] is not None and "pitch" not in ch


def split_tones(found, dur):
    """What generate() takes: the sources without the bands made from a Tone, and for each band one more source
    that holds those tones.  Where two sources have a Tone in the same band at once, the louder one is made a tone."""
    S = int(round(dur * FS)) // SPS
    freq, lev, who = np.zeros((NB, S)), np.full((NB, S), -np.inf), np.full((NB, S), -1)
    main = [{"stretches": copy.deepcopy(s["stretches"]), "stop": s["stop"]} for s in found]
    wants, loci = [], []
    for i, s in enumerate(main):
        recs = s["stretches"]
        for j, r in enumerate(recs):
            a = int(round(r["time"] / A.STEP))
            e = min(int(round((recs[j + 1]["time"] if j + 1 < len(recs) else s["stop"]) / A.STEP)), S)
            for b in range(NB):
                if e > a and uses_tone(r["channels"], b):
                    wants.append((r["channels"]["bands"][b], i, j, b, a, e))
    for level, i, j, b, a, e in sorted(wants, reverse=True):
        if not np.isfinite(lev[b, a:e]).any():
            ch = main[i]["stretches"][j]["channels"]
            part = float(np.clip((ch.get("tone_shares") or [None] * NB)[b] or 0.75, 0.0, 1.0))      # the share of the band the tone holds
            freq[b, a:e], lev[b, a:e], who[b, a:e] = ch["tones"][b], level + 10 * np.log10(part), len(loci)
            loci.append(main[i]["stretches"][j]["locus"])
            ch["bands"] = [(None if part > 0.99 else v + 10 * np.log10(1 - part)) if k == b else v for k, v in enumerate(ch["bands"])]
    extra = []
    for b in range(NB):
        recs, s = [], 0
        while s < S:
            e = s + 1
            while e < S and freq[b, e] == freq[b, s] and lev[b, e] == lev[b, s] and who[b, e] == who[b, s]:
                e += 1
            if freq[b, s] > 0:
                recs.append({"time": round(s * A.STEP, 3), "locus": loci[who[b, s]],
                             "channels": {"bands": [lev[b, s] if k == b else None for k in range(NB)], "harmonicity": 1.0,
                                          "pitch": float(freq[b, s]), "follows": [1.0 if k == b else None for k in range(NB)]}})
            elif recs:                                 # the tone has stopped
                recs.append({"time": round(s * A.STEP, 3), "locus": recs[-1]["locus"], "channels": {"bands": [None] * NB, "harmonicity": 0.0}})
            s = e
        if recs:
            extra.append({"stretches": recs, "stop": dur})
    return main + extra


def events(sound, src, by_band):
    """Each Feature's events for one source, the Tone of each band among them.  With by_band a band, and what is
    read from that band alone, is judged in every reading in which no later sound has taken one of its own cells."""
    fe = A.feature_events(sound)
    if by_band:
        for b in range(NB):
            rows = A.BAND_OF == b
            recs = [dict(r, _clean=not src["covered"][rows, int(round(r["time"] / A.STEP)):int(round(r["time"] / A.STEP)) + A.GRID].any())
                    for r in sound["stretches"]]
            part = A.feature_events(dict(sound, stretches=recs))["features"]
            for name in ("band_%d", "follows_%d", "direction_band_%d", "tone_%d", "tone_share_%d"):
                if name % (b + 1) in part:
                    fe["features"][name % (b + 1)] = part[name % (b + 1)]
    return fe


def rebuilt(fe, steps=None):
    """Readings every 20 ms made from one source's events alone, the Tone of each band among them.  With `steps`
    (how many 5 ms steps the recording has) a move of the Pitch is played as a slide, as in clip 6b."""
    out = A.rebuilt(fe) if steps is None else sliding(fe, steps)
    for r in out["stretches"]:
        r["channels"]["tones"] = [A.value_at(fe["features"].get("tone_%d" % (b + 1), []), r["time"], True) for b in range(NB)]
        r["channels"]["tone_shares"] = [A.value_at(fe["features"].get("tone_share_%d" % (b + 1), []), r["time"]) for b in range(NB)]
    return out


def sound(name):
    """(recording, what the ear heard, its sources read 20 ms at a time, samples of silence in front, the values generate() uses)."""
    kind, key = SOUNDS[name]
    if kind == "real-on":
        lr, H, _ = heard(key)                          # the readings kept on disk were made with the Pitch read over 20 ms
        return lr, H, A.follow(H), int(LEAD * FS), tuple(k for k in A.OWN_MOVES if k not in ("direction", "direction_by_band"))
    M.TD_SPAN_US = TD0
    lr = T.mics([(T.sentence(*key)[0], 0.0, 1.5)])[0] if kind == "voice" else M.scene(only=[key])
    H = A.hear(lr)
    return lr, H, A.follow(H), 0, A.OWN_MOVES


def facts(job):
    name, k, t_max = job
    lr, H, S, lead, use = sound(name)
    W = with_tones(H, S, stretch_steps(k, t_max))
    sounding, toned, used = np.zeros(NB), np.zeros(NB), np.zeros(NB)
    for s in W:
        for r in s["stretches"]:
            ch = r["channels"]
            for b in range(NB):
                if ch["bands"][b] is not None:
                    sounding[b] += 1
                    toned[b] += ch["tones"][b] is not None
                    used[b] += uses_tone(ch, b)
    n0 = sum(sum(A.count_events(A.feature_events(s)).values()) for s in S)
    n1 = sum(sum(A.count_events(A.feature_events(s)).values()) for s in W)
    secs = lr.shape[1] / FS - lead / FS
    return ("%-34s band readings %5d, with a Tone %3.0f%%, made a tone %3.0f%%; events a second %5.0f -> %5.0f\n   by band, %% with a Tone: %s"
            % (name.replace("-from-switch-on", ""), sounding.sum(), 100 * toned.sum() / max(sounding.sum(), 1), 100 * used.sum() / max(sounding.sum(), 1),
               n0 / secs, n1 / secs, " ".join("%3s" % ("--" if sounding[b] == 0 else "%.0f" % (100 * toned[b] / sounding[b])) for b in range(NB))))


def make(name):
    lr, H, S, lead, use = sound(name)
    dur = lr.shape[1] / FS
    W = with_tones(H, S)
    real = SOUNDS[name][0] == "real-on"
    clips = {READ: A.generate(split_tones(W, dur), dur, use),
             EVENTS: A.generate(split_tones([rebuilt(events(s, H.sources[s["_source"]], real), lr.shape[1] // SPS) for s in W], dur), dur, use)}
    one = T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
    scale = np.abs(one).max() / np.abs(lr[:, lead:]).max() / 0.9    # the gain the other clips of this sound were given (write_wav adds its own 0.9)
    tops = {}
    for label, y in clips.items():
        y = y[:, lead:] * scale
        tops[label[:2]] = round(float(np.abs(y).max()), 2)
        M.write_wav("trial-steps-%s-%s.wav" % (name, label), y / max(1.0, np.abs(y).max()))
    return "%-34s gain %.3f, tops %s" % (name, scale, tops)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "facts":
        k, t_max = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (K, T_MAX)
        print("K %g, longest stretch %g s; steps of 5 ms each band is heard for: %s" % (k, t_max, " ".join(map(str, stretch_steps(k, t_max)))))
        jobs = [(n, k, t_max) for n in SOUNDS]
    else:
        jobs = list(SOUNDS)
    with Pool(len(jobs)) as pool:
        for line in pool.map({"facts": facts, "make": make}[mode], jobs, chunksize=1):
            print(line)
