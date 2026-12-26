"""The sounds never studied: four real places and four sentences of the two unused voices, built through the same
pipelines as the twelve studied sounds and scored, so that a later fix can be held against them.

The eight are added at run time, in this process only, to the tables the existing scripts look sounds up in.
No existing script is edited and no list an existing script iterates over on disk is changed, so these clips
never reach the web page.  Only one total per sound and clip is ever printed: nothing inside them is shown.

Run from the page folder (research/egocentric-perception/feature-extraction-examples):
  python3 sound-trials/sounds_never_studied.py build [6] [11]             clips 1, 6 and 11 of the eight (1 and 6 come together;
                                                                          name 6 or 11 to build only those)
  python3 sound-trials/sounds_never_studied.py build-with <module> <function> [setup]
        a later clip: <function>(name) of the trial script <module> (a file in sound-trials/) for each of the eight, after
        <setup>() of the same module if one is named, run once in each worker
  python3 sound-trials/sounds_never_studied.py score <clip number>        one line for each of the eight
  python3 sound-trials/sounds_never_studied.py score-studied <clip number>  the same for the twelve studied sounds
  python3 sound-trials/sounds_never_studied.py same-as-on-disk <studied sound>
        clip 11 of a studied sound made again in memory (nothing written), against its file on disk: shows whether
        the clip 11 pipeline still makes what the studied totals were measured on
A score line is: the total of audible differences, then the sums kept apart (under the ear's threshold;
outside the ear's range), as sound-trials/differences_a_listener_could_hear.py adds them up.
"""
import importlib
import sys
from multiprocessing import Pool

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import differences_a_listener_could_hear as D
import heard_from_switch_on as H
import levels_at_every_step as L
import quality_steps as Q
import sound_step_comparisons as C

R, N, Z, M = L.R, L.N, L.Z, L.M
PLACES = {"cafe": "cafe", "livingroom": "living-room", "office": "office", "station": "train-station"}
VOICES = {"second-woman-sentence-7": ("clb", 7), "second-woman-sentence-23": ("clb", 23),
          "second-man-sentence-12": ("rms", 12), "second-man-sentence-31": ("rms", 31)}
NAMES = [v + "-from-switch-on" for v in PLACES.values()] + list(VOICES)
JOBS = [(v + "-from-switch-on", "real-on", k, v) for k, v in PLACES.items()] + [(n, "voice", key, n) for n, key in VOICES.items()]
KEEP = ("1-recorded", C.EVENTS)                         # of the clips one() makes, only clips 1 and 6 are written

H.PLACES.update(PLACES)
Z.SOUNDS.update({n: (kind, key) for n, kind, key, _ in JOBS})
Q.VOICES.update(VOICES)
R.VOICES.update({n: n.replace("-", " ") for n in VOICES})
C.SOUNDS.extend(JOBS)
D.SOUNDS.extend(NAMES)

_write = M.write_wav


def write_some(name, x):
    if not any(name.endswith("-%s.wav" % label) for label in KEEP):
        return
    _write(name, x)


def clips_1_and_6(job):
    M.write_wav = write_some
    try:
        C.one(job)
    finally:
        M.write_wav = _write
    return job[0]


def clip_11(name):
    # make() reads a clip it compares with (10 for a voice, 9 otherwise), which the eight do not have: clip 1 stands in.
    # It only prints that comparison; clip 11 itself does not depend on it.
    R.CLIPS, N.LABEL = ("1-recorded",) + R.CLIPS[1:], "1-recorded"
    L.make(name)
    return name


def later(job):
    module, function, setup, name = job
    mod = importlib.import_module(module)
    if setup:
        getattr(mod, setup)()
    getattr(mod, function)(name)
    return name


def run(fn, jobs):
    with Pool(min(8, len(jobs))) as pool:
        for name in pool.imap_unordered(fn, jobs):
            print("built", name, flush=True)


def score(names, number):
    with Pool(min(8, len(names))) as pool:
        for sound, s, _ in pool.imap(D.one, [(n, number) for n in names]):
            if s is None:
                print("%-34s no clip %s" % (sound, number))
            else:
                print("%-34s audible %6.2f   under the ear's threshold %6.2f   outside the ear's range %6.2f"
                      % (sound, sum(s[k] for k in D.KINDS), s[D.APART[1]], s[D.APART[2]]), flush=True)


if __name__ == "__main__":
    mode, rest = sys.argv[1], sys.argv[2:]
    if mode == "build":
        if not rest or "6" in rest:
            run(clips_1_and_6, JOBS)                   # clip 11 takes its gain from clip 1, so clip 1 comes first
        if not rest or "11" in rest:
            run(clip_11, NAMES)
    elif mode == "same-as-on-disk":
        import numpy as np
        name = rest[0]
        assert name in D.SOUNDS[:12], "only a studied sound may be checked this way"
        lr, lead, made = L.ways(name, only=(L.WAYS[3],))
        one = L.T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
        y = np.clip(made[L.WAYS[3]][0][:, lead:] * np.abs(one).max() / np.abs(lr[:, lead:]).max() / 0.9, -1, 1) * 0.9
        disk = L.T.read_wav(D.clip_file(name, "11"))[0]
        m = min(y.shape[1], disk.shape[1])
        print("%s: largest sample difference %.5f (one step of 16 bits is %.5f), lengths %d and %d"
              % (name, np.abs(y[:, :m] - disk[:, :m]).max(), 1 / 32768, y.shape[1], disk.shape[1]))
    elif mode == "build-with":
        run(later, [(rest[0], rest[1], rest[2] if len(rest) > 2 else None, n) for n in NAMES])
    elif mode == "score":
        score(NAMES, rest[0])
    elif mode == "score-studied":
        score(D.SOUNDS[:12], rest[0])
