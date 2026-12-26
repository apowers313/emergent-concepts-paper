"""Two trials, not part of the page, for sounds a listener named as lost in the real places heard from switch-on.

Trial "band by band".  Each Feature's events are made from clean readings only, and a reading is clean only if
no later sound lies over any part of the source.  A source that goes on under later sounds (a hum under
footsteps) is then judged from few readings, and a note that swells in one band while a later sound lies over
other bands gets no events.  Here a band is judged in every reading in which no later sound has taken one of
that band's own cells.  Features read from the whole source (Pitch, Harmonicity, Peak) are judged as before.

Trial "Peak as a tone".  A tone above the Pitch extractor's 1,300 Hz, or one that is a small part of its
source, gets no Pitch and is generated from noise.  The Peak (the frequency that stands out most from its
neighbors) is read but the generator does not use it.  Here a reading with a Peak and no Pitch is generated
with a tone at the Peak in the Peak's band, and noise elsewhere.

Run from the page folder:
  python3 sound-trials/two_trials_for_named_losses.py facts     how often each applies, no sound made
  python3 sound-trials/two_trials_for_named_losses.py make      the clips
"""
import copy
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
from heard_from_switch_on import FS, LEAD, PLACES, heard

USE = tuple(k for k in A.OWN_MOVES if k not in ("direction", "direction_by_band"))
BY_BAND = "7-events-with-each-band-judged-on-its-own"
PEAK = "5b-with-the-peak-played-as-a-tone"


def band_by_band(sound, src):
    """As A.feature_events, with each band judged in every reading in which none of its own cells is taken."""
    fe = A.feature_events(sound)
    for b in range(A.N_BANDS):
        rows = A.BAND_OF == b
        recs = [dict(r, _clean=not src["covered"][rows, int(round(r["time"] / A.STEP)):int(round(r["time"] / A.STEP)) + A.GRID].any())
                for r in sound["stretches"]]
        part = A.feature_events(dict(sound, stretches=recs))["features"]
        for name in ("band_%d" % (b + 1), "follows_%d" % (b + 1), "direction_band_%d" % (b + 1)):
            if name in part:
                fe["features"][name] = part[name]
    return fe


def peak_as_tone(found):
    """Readings in which a Peak and no Pitch was read, given a tone at the Peak in the Peak's band."""
    out = []
    for s in found:
        recs = copy.deepcopy(s["stretches"])
        for r in recs:
            ch = r["channels"]
            if "peak" in ch and "pitch" not in ch:
                b = int(np.clip(np.searchsorted(A.BAND_EDGES, ch["peak"], "right") - 1, 0, A.N_BANDS - 1))
                ch["pitch"], ch["follows"] = float(ch["peak"]), [1.0 if k == b else 0.0 for k in range(A.N_BANDS)]
        out.append({"stretches": recs, "stop": s["stop"]})
    return out


def band_power(recs, dur):
    return sum(sum(10 ** (b / 10) for b in r["channels"]["bands"] if b is not None) * d for r, d in zip(recs, dur))


def facts(key):
    lr, H, S = heard(key)
    n = sum(len(s["stretches"]) for s in S)
    clean = sum(r["_clean"] for s in S for r in s["stretches"])
    cells = used = 0
    read = whole = by_band = 0.0
    for s, src in zip(S, H.sources):
        for r in s["stretches"]:
            s0 = int(round(r["time"] / A.STEP))
            for b, lev in enumerate(r["channels"]["bands"]):
                if lev is not None:
                    cells += 1
                    used += not src["covered"][A.BAND_OF == b, s0:s0 + A.GRID].any()
        recs = s["stretches"]
        read += band_power(recs, [r["_len"] for r in recs])
        for fe, name in ((A.feature_events(s), "whole"), (band_by_band(s, src), "by_band")):
            R = A.rebuilt(fe)["stretches"]
            p = band_power(R, [0.02] * len(R))
            whole, by_band = (whole + p, by_band) if name == "whole" else (whole, by_band + p)
    peak = sum("peak" in r["channels"] and "pitch" not in r["channels"] for s in S for r in s["stretches"])
    pitch = sum("pitch" in r["channels"] for s in S for r in s["stretches"])
    return ("%-9s readings %4d, clean %3d%%; band readings with none of the band's cells taken %3d%%; power the events call for against the readings: "
            "%+5.1f dB as now, %+5.1f dB band by band; readings with a Pitch %3d%%, with a Peak and no Pitch %3d%%"
            % (key, n, 100 * clean / n, 100 * used / cells, 10 * np.log10(whole / read), 10 * np.log10(by_band / read), 100 * pitch / n, 100 * peak / n))


def make(key):
    lr, H, S = heard(key)
    dur = lr.shape[1] / FS
    lead = int(LEAD * FS)
    clips = {PEAK: A.generate(peak_as_tone(S), dur, USE),
             BY_BAND: A.generate([A.rebuilt(band_by_band(s, src)) for s, src in zip(S, H.sources)], dur, USE)}
    name = PLACES[key] + "-from-switch-on"
    one = T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
    scale = np.abs(one).max() / np.abs(lr[:, lead:]).max() / 0.9    # the gain the other clips of this sound were given (write_wav adds its own 0.9)
    peaks = {}
    for label, y in clips.items():
        y = y[:, lead:] * scale
        peaks[label] = round(float(np.abs(y).max()), 2)
        M.write_wav("trial-steps-%s-%s.wav" % (name, label), y)
    return key, round(float(scale), 3), peaks


if __name__ == "__main__":
    with Pool(6) as pool:
        for line in pool.map({"facts": facts, "make": make}[sys.argv[1]], PLACES, chunksize=1):
            print(line)
