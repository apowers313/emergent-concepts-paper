"""A check: is a difference heard in a generated clip a fault of the feature extractors, or of the way sound is
made from what they emit?  Four measurements that need no ear.

  ladder   For the two voices, every clip of the comparison page: in the stretches where the recorded voice is
           voiced, how much of the sound repeats from one period to the next (40 ms at a time, with the page's
           own repetition measure), and how often the period found is the recorded voice's.
  told     What the generator is told about the voiced parts of the two voices: readings with no Pitch (made as
           noise), Pitch off, the size of the Pitch's steps, the share of a voiced reading it is told to make
           from noise.  For clip 6 (the page), clip 8 (the trial) and clip 6c (the pitch followed closely).
  round    The round trip.  Sound is made from the sources' readings (or events); the same extractors then read
           that sound in the same cells.  A Feature that comes back as it went in was played faithfully: what
           still sounds different is something the Features do not hold.  A Feature that comes back changed was
           changed on the way to sound.
  note     The stairwell's low note, 3.0 to 3.8 s: each of its overtones in each clip against the recording.

  slides   Clip 8 of the two voices as it is, and made again with each move of the Pitch played as a slide.

Run from the page folder:  python3 sound-trials/extraction_or_generation.py ladder|told|round|note|slides
"""
import copy
import sys
from multiprocessing import Pool
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
import tone_in_each_band_trial as Z                    # patches the Pitch reading: Z._measure and Z._repeats are the page's own
from close_pitch_trial import close_pitch, with_pitch
from sound_step_comparisons import one_value, sliding

FS, SPS, NB = 16000, M.SPS, A.N_BANDS
VOICES = {"woman-sentence-1": "the woman's first sentence", "man-sentence-3": "the man's third sentence"}
LADDER = ["1-recorded", "2-through-the-ear-and-back", "3-only-what-sources-hold", "4-tone-or-noise", "4b-with-the-pitch-followed-closely",
          "5-levels-in-18-bands", "5c-with-a-tone-read-in-each-band", "6-each-features-events",
          "6b-with-each-pitch-move-played-as-a-slide", "6c-with-the-pitch-followed-closely", "8-events-with-a-tone-read-in-each-band",
          "9-events-with-the-pitch-read-over-four-of-its-periods"]
HIGH = M.CF > 1500.0


def clip(name, label):
    return T.read_wav("%s/trial-steps-%s-%s.wav" % (M.SND, name, label))[0]


# ---------- ladder ----------
HEAD = "  %-46s %9s %9s %9s %9s" % ("clip", "repeats", ">= 0.5", "period ok", "high part")


def row(label, y, careful):
    """One clip: in the stretches where the recorded voice is voiced, how it repeats."""
    bands, P = M.listen(y)
    Hc = SimpleNamespace(bands=bands)
    g = np.ones((len(M.CF), 8 * SPS))
    rows = []
    for s in range(4, min(P.shape[2], len(careful)) - 4, 4):
        ref = careful[s - 4:s + 4]
        if (ref > 0).all():
            w = P[:, :, s - 4:s + 4].mean(0).mean(1)
            pitch, strength, at = Z._repeats(Hc, w, (s - 4) * SPS, (s + 4) * SPS, g)
            high = float((at * w)[HIGH].sum() / w[HIGH].sum()) if at is not None else 0.0
            rows.append((strength, abs(pitch / np.median(ref) - 1) <= 0.03, high))
    r = np.array(rows, float)
    return "  %-46s %9.2f %8.0f%% %8.0f%% %9.2f" % (label, np.median(r[:, 0]), 100 * (r[:, 0] >= 0.5).mean(), 100 * r[:, 1].mean(), np.median(r[:, 2]))


def ladder(name):
    careful = close_pitch(clip(name, "1-recorded").mean(0))
    return "\n".join(["\n%s: where the recorded voice is voiced, 40 ms at a time" % VOICES[name], HEAD]
                     + [row(label, clip(name, label), careful) for label in LADDER])


def slides(name):
    """Clip 8 as it is on disk, and made again with each move of the Pitch played as a slide, as clip 6b is."""
    lr, H, S, lead, use = Z.sound(name)
    dur, careful = lr.shape[1] / FS, close_pitch(lr.mean(0))
    found = []
    for s in Z.with_tones(H, S):
        fe = Z.events(s, H.sources[s["_source"]], False)
        r = A.rebuilt(fe)
        r["stretches"] = Z.rebuilt(fe)["stretches"]
        for a, b in zip(r["stretches"], sliding(fe, lr.shape[1] // SPS)["stretches"]):
            if "pitch" in b["channels"]:
                a["channels"]["pitch"] = b["channels"]["pitch"]
        found.append(r)
    y = A.generate(Z.split_tones(found, dur), dur, use)
    return "\n".join(["\n%s" % VOICES[name], HEAD] + [row(label, clip(name, label), careful) for label in (LADDER[8], LADDER[10])]
                     + [row("8 made again with Pitch moves as slides", y, careful)])


# ---------- told ----------
def page_readings(H):
    """The sources read with the page's own Pitch, not the trial's."""
    A.measure, A.repeats = Z._measure, Z._repeats
    try:
        return A.follow(H)
    finally:
        A.measure, A.repeats = Z.measure, Z.repeats


def told(name):
    lr, H, S, lead, use = Z.sound(name)
    steps = lr.shape[1] // SPS
    careful = close_pitch(lr.mean(0))
    S0 = page_readings(H)
    S_close = [dict(s, stretches=one_value(c["stretches"])) for s, c in zip(S0, with_pitch(S0, careful))]
    W = Z.with_tones(H, S)
    ways = {"clip 6: the Pitch read over 20 ms": [A.rebuilt(A.feature_events(s)) for s in S0],
            "clip 8: the trial": [Z.rebuilt(Z.events(s, H.sources[s["_source"]], False)) for s in W],
            "clip 6c: the pitch followed closely": [sliding(A.feature_events(s), steps) for s in S_close]}
    out = ["\n%s: what the generator is told in the readings where the recorded voice is voiced throughout" % VOICES[name]]
    for label, found in ways.items():
        n = no_pitch = off = octave = false = unvoiced = 0
        jumps, noise, power = [], 0.0, 0.0
        for s in found:
            last = None
            for r in s["stretches"]:
                s0 = int(round(r["time"] / A.STEP))
                ref, ch = careful[s0:s0 + 4], r["channels"]
                p = float(np.median(np.atleast_1d(ch["pitch"]))) if "pitch" in ch else None
                if len(ref) == 4 and (ref == 0).all():
                    unvoiced += 1
                    false += p is not None
                if len(ref) == 4 and (ref > 0).all():
                    n += 1
                    if p is None:
                        no_pitch += 1
                    else:
                        ratio = p / np.median(ref)
                        off += abs(ratio - 1) > 0.03
                        octave += min(abs(ratio / 2 - 1), abs(ratio * 2 - 1)) <= 0.06
                if p is not None:
                    if last is not None:
                        jumps.append(abs(p / last - 1))
                    for b, lev in enumerate(ch["bands"]):
                        if lev is not None:
                            v = (ch.get("follows") or [None] * NB)[b]
                            v = ch["harmonicity"] if v is None else v
                            noise, power = noise + (1 - min(max(v, 0), 1)) * 10 ** (lev / 10), power + 10 ** (lev / 10)
                last = p
        j = np.array(jumps)
        out.append("  %-38s voiced readings %3d: no Pitch %2d, Pitch more than 3%% off %2d (an octave off %2d); a Pitch in %d of %d readings without voice"
                   % (label, n, no_pitch, off, octave, false, unvoiced))
        out.append("  %-38s from one reading to the next the Pitch moves %.1f%% (middle), more than 3%% in %.0f%%; share of a reading with a Pitch made from noise %.0f%%"
                   % ("", 100 * np.median(j), 100 * (j > 0.03).mean(), 100 * noise / power))
    return "\n".join(out)


# ---------- round trip ----------
TOLS = {"level": 1.0, "band": 3.0, "harmonicity": 0.1, "follows": 0.3, "spread": 0.1}


def round_trip(name):
    lr, H, S, lead, use = Z.sound(name)
    dur = lr.shape[1] / FS
    W = Z.with_tones(H, S)
    real = Z.SOUNDS[name][0] == "real-on"
    ways = {"from the readings (clip 5c)": W,
            "from the events (as clip 8, Pitch moves as steps)": [dict(Z.rebuilt(Z.events(s, H.sources[s["_source"]], real)), _source=s["_source"]) for s in W]}
    out = ["\n%s" % name.replace("-from-switch-on", "")]
    for label, found in ways.items():
        y = A.generate(Z.split_tones(found, dur), dur, use)
        H2 = copy.copy(H)
        H2.bands, H2.P = M.listen(y)
        c = {k: [] for k in ("level", "band", "harmonicity", "follows", "spread", "center", "peak", "pitch", "tone")}
        signed = {"harmonicity": [], "follows": [], "band": []}
        lost = {"pitch": 0, "peak": 0, "tone": 0}
        gained = {"pitch": 0, "peak": 0, "tone": 0}
        steps = Z.stretch_steps()
        for s in found:
            src = H.sources[s["_source"]]
            src2 = dict(src, power=H2.P * src["own"][None])
            for r in s["stretches"]:
                s0 = int(round(r["time"] / A.STEP))
                s1 = min(s0 + A.GRID, src["stop"])
                m = Z.measure(H2, src2, s0, s1) if s1 > s0 else None
                if m is None:
                    continue
                a, b = r["channels"], m["channels"]
                b["tones"] = Z.band_tones(H2, src2, s0, s1, steps)[0]
                if "level" in a:
                    c["level"].append(abs(b["level"] - a["level"]) <= TOLS["level"])
                    c["spread"].append(abs(b["spread"] - a["spread"]) <= TOLS["spread"])
                    c["center"].append(abs(b["center"] / a["center"] - 1) <= 0.06)
                voiced = "pitch" in a and "pitch" in b
                if "pitch" in a or "pitch" in b:
                    c["harmonicity"].append(abs(b["harmonicity"] - a["harmonicity"]) <= TOLS["harmonicity"])
                    signed["harmonicity"].append(b["harmonicity"] - a["harmonicity"])
                for k in ("pitch", "peak"):
                    if k in a and k in b:
                        c[k].append(abs(b[k] / a[k] - 1) <= A.TOL[k])
                    lost[k] += k in a and k not in b
                    gained[k] += k not in a and k in b
                for i in range(NB):
                    if a["bands"][i] is not None and b["bands"][i] is not None:
                        c["band"].append(abs(b["bands"][i] - a["bands"][i]) <= TOLS["band"])
                        signed["band"].append(b["bands"][i] - a["bands"][i])
                    if voiced and a.get("follows") and a["follows"][i] is not None and b["follows"][i] is not None:
                        c["follows"].append(abs(b["follows"][i] - a["follows"][i]) <= TOLS["follows"])
                        signed["follows"].append(b["follows"][i] - a["follows"][i])
                    ta, tb = (a.get("tones") or [None] * NB)[i], b["tones"][i]
                    if "pitch" not in a:               # a Tone is only made a tone in a reading without a Pitch
                        if ta is not None and tb is not None:
                            c["tone"].append(abs(tb / ta - 1) <= A.TOL["tone"])
                        lost["tone"] += ta is not None and tb is None
                        gained["tone"] += ta is None and tb is not None
        out.append("  made %s, read again in the same cells: share that comes back within its tolerance" % label)
        for k, v in c.items():
            if v:
                extra = ""
                if k in signed:
                    extra += "; on average it comes back %+.2f" % np.mean(signed[k])
                if k in lost:
                    extra += "; went in and did not come back %d, came back without going in %d" % (lost[k], gained[k])
                out.append("    %-12s %4.0f%% of %5d%s" % (k, 100 * np.mean(v), len(v), extra))
            elif k in lost and (lost[k] or gained[k]):
                out.append("    %-12s none in both; went in and did not come back %d, came back without going in %d" % (k, lost[k], gained[k]))
    return "\n".join(out)


# ---------- the stairwell's low note ----------
def note():
    name, t0, t1, f = "stairwell-from-switch-on", 3.0, 3.8, 72.5
    labels = ["1-recorded", "2-through-the-ear-and-back", "5-levels-in-18-bands", "7-events-with-each-band-judged-on-its-own",
              "5c-with-a-tone-read-in-each-band", "8-events-with-a-tone-read-in-each-band", "9-events-with-the-pitch-read-over-four-of-its-periods"]
    n = int((t1 - t0) * FS)
    nfft = 1 << 17
    fr = np.fft.rfftfreq(nfft, 1 / FS)
    spec = {}
    for label in labels:
        x = clip(name, label)[:, int(t0 * FS):int(t0 * FS) + n]
        spec[label] = (np.abs(np.fft.rfft(x * np.hanning(n), nfft, axis=-1)) ** 2).sum(0)
    line = lambda P, k: P[(fr > k * f - 4) & (fr < k * f + 4)].sum()
    ref = spec[labels[0]]
    ks = range(1, 15)
    print("\nThe stairwell's low note, %.1f to %.1f s: each overtone of %.1f Hz against the recording, in dB (the recording's own row: share of its power)" % (t0, t1, f))
    print("  %-44s %s  %8s %8s" % ("clip", " ".join("%5d" % round(k * f) for k in ks), "all", "<100 Hz"))
    tot = ref[(fr > 20)].sum()
    print("  %-44s %s  %7.0f%% %7.0f%%" % ("1-recorded, % of power", " ".join("%5.1f" % (100 * line(ref, k) / tot) for k in ks),
                                              100 * sum(line(ref, k) for k in ks) / tot, 100 * ref[(fr > 20) & (fr < 100)].sum() / tot))
    for label in labels[1:]:
        P = spec[label]
        print("  %-44s %s  %+8.1f %+8.1f" % (label, " ".join("%+5.0f" % (10 * np.log10(line(P, k) / line(ref, k) + 1e-9)) for k in ks),
                                              10 * np.log10(sum(line(P, k) for k in ks) / sum(line(ref, k) for k in ks)),
                                              10 * np.log10(P[(fr > 20) & (fr < 100)].sum() / ref[(fr > 20) & (fr < 100)].sum() + 1e-9)))
    print("  whole sound in the window against the recording, dB: " + ", ".join("%s %+.1f" % (label[:2].strip("-"), 10 * np.log10(spec[label][fr > 20].sum() / tot)) for label in labels[1:]))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "note":
        note()
    else:
        jobs = list(VOICES) if mode in ("ladder", "told", "slides") else list(VOICES) + ["made-up-hum", "made-up-hiss", "made-up-knocks"]
        with Pool(len(jobs)) as pool:
            for text in pool.map({"ladder": ladder, "told": told, "round": round_trip, "slides": slides}[mode], jobs, chunksize=1):
                print(text)
