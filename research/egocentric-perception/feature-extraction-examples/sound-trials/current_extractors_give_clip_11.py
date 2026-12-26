"""A check: the page folder's current_audio_extractors.py makes clip 11 of every studied sound, sample by sample
as the wav on disk, and the same events a second as clip_11_rebuilt_in_memory.py (a one-off check, not kept in the repository) prints.  Writes nothing.

Run from the page folder:  python3 sound-trials/current_extractors_give_clip_11.py [sound ...]
"""
import os
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, ".")
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import current_audio_extractors as C
import make_audio_examples as M
import make_audio_tests as T
from heard_from_switch_on import heard

A, FS, SPS = C.A, C.FS, C.SPS
TD0 = M.TD_SPAN_US                                     # heard() sets the real places' spacing for good
LABEL = "11-as-10-with-levels-at-every-step-where-there-is-no-pitch"
PLACES = {"birds": "forest-with-birds", "rain": "rain-on-a-roof", "workshop": "workshop", "hallway": "stairwell",
          "kitchen": "kitchen-dishes", "street": "city-street"}
SOUNDS = {"made-up-hum": ("simple", "hum"), "made-up-whistle": ("simple", "whistle"), "made-up-hiss": ("simple", "hiss"),
          "made-up-knocks": ("simple", "knocks"), "woman-sentence-1": ("voice", ("slt", 1)), "man-sentence-3": ("voice", ("bdl", 3))}
SOUNDS.update({v + "-from-switch-on": ("real-on", k) for k, v in PLACES.items()})


def check(name):
    kind, key = SOUNDS[name]
    if kind == "real-on":
        lr, H, _ = heard(key)
        lead = int(0.2 * FS)
        assert np.array_equal(C.from_switch_on(lr[:, lead:]), lr), "from_switch_on differs from the kept recording"
        H.sources = A.sources(H)
        use = tuple(k for k in A.OWN_MOVES if k not in ("direction", "direction_by_band"))
    else:
        M.TD_SPAN_US = TD0
        lr = T.mics([(T.sentence(*key)[0], 0.0, 1.5)])[0] if kind == "voice" else M.scene(only=[key])
        H, lead, use = A.hear(lr), 0, A.OWN_MOVES
    dur = lr.shape[1] / FS
    tol = A.TOL["follows"]
    F = C.own(H, by_band=kind == "real-on")
    assert A.TOL["follows"] == tol, "own() left the tolerance changed"
    assert all(H.sources[fe["_source"]] is not None for fe in F) and len({fe["_source"] for fe in F}) == len(F)
    y = C.made(F, dur, use)
    secs = dur - lead / FS
    count = {k: sum(A.count_events(fe).get(k, 0) for fe in F) / secs for k in ("band", "pitch")}
    count["all"] = sum(sum(A.count_events(fe).values()) for fe in F) / secs
    one = T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
    y = np.clip(y[:, lead:] * (np.abs(one).max() / np.abs(lr[:, lead:]).max() / 0.9), -1.0, 1.0)
    y = np.clip(y / max(1.0, np.max(np.abs(y))) * 0.9, -1, 1)            # as M.write_wav writes it
    mine = (y * 32767).astype("<i2").astype(float) / 32768
    disk = T.read_wav("%s/trial-steps-%s-%s.wav" % (M.SND, name, LABEL))[0]
    same = mine.shape == disk.shape and np.array_equal(mine, disk)
    most = np.abs(mine - disk).max() * 32768 if mine.shape == disk.shape else float("nan")
    return "%-34s %s (largest difference %g of 32768); events a second %d (Pitch %d, band levels %d)" % (
        name, "identical" if same else "DIFFERENT", most, count["all"], count["pitch"], count["band"])


def demos():
    """The page's demos of a few Features alone: each must run and give finite sound."""
    M.TD_SPAN_US = TD0
    lr = M.scene(only=["hum"])
    H = A.hear(lr)
    F = C.own(H)
    out = []
    for use in (("level",), ("center",), ("center", "spread", "peak"), ("pitch",), ("pitch", "harmonicity"),
                ("rise_time",), ("direction",), ("level_difference",)):
        y = C.made(F, lr.shape[1] / FS, use)
        assert np.isfinite(y).all() and np.abs(y).max() > 0, use
        out.append("%s rms %.4f" % ("+".join(use), float(np.sqrt(np.mean(y ** 2)))))
    return "demos without bands, made-up hum: " + "; ".join(out)


def run_one(job):
    return demos() if job == "demos" else check(job)


if __name__ == "__main__":
    jobs = sys.argv[1:] or ["demos"] + list(SOUNDS)
    with Pool(min(8, len(jobs))) as pool:
        for text in pool.map(run_one, jobs, chunksize=1):
            print(text, flush=True)
