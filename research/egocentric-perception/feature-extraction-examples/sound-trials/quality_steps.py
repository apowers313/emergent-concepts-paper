"""A trial, not part of the page: at which step from the recording to the generated clip is the quality lost?

The woman's first sentence and the man's third, in six clips.  Each clip takes away one more thing:
  1 recorded                          the two-microphone recording
  2 through the ear and back          the recording split into the ear's 40 channels (100 to 6,500 Hz) and put together again
  3 only what sources hold            the same, keeping only the parts that some source holds
  4 tone or noise for the voice       the voice's own fine detail replaced by a tone at the Pitch or by noise, with the
                                      level of each of the 40 channels and the Pitch read every 20 ms
  5 levels in 18 bands                the same with the levels in the 18 bands: every reading as the extractors emit it
  6 each Feature's events             every Feature as holds and moves within its tolerance: as on the page
  7 step 6, Pitch read over 60 ms     as step 6, but the Pitch, the Harmonicity and the share of each band that follows the
                                      Pitch are read over the 60 ms around each reading; every other Feature as before
(Reading the levels every 5 ms was tried and dropped: a low voice has pitch periods longer than 5 ms, so a step
can hold no pulse of the tone at all, and the generator then turns that step up without limit.)
For each clip: how far the ear's picture of it lies from the ear's picture of the recording.

Run from the page folder:  python3 sound-trials/quality_steps.py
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

FS = 16000
VOICES = {"woman-sentence-1": ("slt", 1), "man-sentence-3": ("bdl", 3)}
FLOOR = 10 ** ((M.FLOOR_DB - 93.0) / 10)

_bands_only = A.channel_levels
A.channel_levels = lambda ch, use: np.asarray(ch["_levels"]) if "_levels" in ch else _bands_only(ch, use)     # a trial reading may say the level of every channel


def channel_db(src, s0, s1):
    """The level of each of the 40 channels of one source over some steps, silent where its band is silent."""
    w = src["power"].mean(0)[:, s0:s1].mean(1)
    loud = (A.band_sum(w) > FLOOR)[A.BAND_OF]
    return np.where(loud & (w > 0), M.db(np.maximum(w, 1e-30)) + 93.0, -np.inf)


def by_channel(H, followed):
    """Each source's readings with the level of every channel added."""
    out = []
    for s in followed:
        src, recs = H.sources[s["_source"]], []
        for r in s["stretches"]:
            s0 = int(round(r["time"] / A.STEP))
            s1 = s0 + int(round(r["_len"] / A.STEP))
            recs.append({"time": r["time"], "channels": dict(r["channels"], _levels=channel_db(src, s0, s1)), "locus": r["locus"]})
        if recs:
            out.append({"stretches": recs, "stop": s["stop"]})
    return out


def wider_pitch(H, followed, extra=4):
    """The same readings with the Pitch, the Harmonicity and the share of each band that follows the Pitch read
    over `extra` more steps on each side, as far as the source reaches."""
    out = []
    for s in followed:
        src, recs = H.sources[s["_source"]], []
        for r in s["stretches"]:
            s0 = int(round(r["time"] / A.STEP))
            s1 = s0 + int(round(r["_len"] / A.STEP))
            m = A.measure(H, src, max(src["start"], s0 - extra), min(src["stop"], s1 + extra), None, trail=True)
            ch = {k: v for k, v in r["channels"].items() if k not in ("pitch", "follows")}
            if m:
                ch.update({k: m["channels"][k] for k in ("harmonicity", "pitch", "follows") if k in m["channels"]})
            recs.append(dict(r, channels=ch))
        out.append(dict(s, stretches=recs))
    return out


def pitch_counts(followed):
    """Readings in all, readings with a Pitch, steps of more than 10 percent between neighboring readings, and
    places where the Pitch stops and starts again within 100 ms."""
    n = have = jumps = gaps = 0
    for s in followed:
        p = [r["channels"].get("pitch") for r in s["stretches"]]
        n, have = n + len(p), have + sum(x is not None for x in p)
        jumps += sum(a is not None and b is not None and abs(np.log2(b / a)) > np.log2(1.1) for a, b in zip(p, p[1:]))
        on = [i for i, x in enumerate(p) if x is not None]
        gaps += sum(1 < j - i <= 6 for i, j in zip(on, on[1:]))
    return n, have, jumps, gaps


def distance(P, Q, n):
    """RMS difference in dB between two ear pictures averaged over n steps, over the cells where the first is loud."""
    k = P.shape[1] // n
    p = P[:, :k * n].reshape(P.shape[0], k, n).mean(2)
    q = Q[:, :k * n].reshape(Q.shape[0], k, n).mean(2)
    loud = p > p.max() * 1e-3
    d = M.db(np.maximum(q, p.max() * 1e-5)) - M.db(p)
    return float(np.sqrt((d[loud] ** 2).mean()))


def one(item):
    name, (voice, n) = item
    x, _ = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    S = A.follow(H)
    whole = H.P.mean(0)
    held = np.clip(sum(src["power"].mean(0) for src in H.sources) / (whole + 1e-12), 0, 1)
    F = [A.feature_events(s) for s in S]
    W = wider_pitch(H, S)
    gen = lambda found: A.generate(found, dur, A.OWN_MOVES)
    clips = [("1-recorded", lr),
             ("2-through-the-ear-and-back", M.cut_out(H, np.ones_like(whole))),
             ("3-only-what-sources-hold", M.cut_out(H, held)),
             ("4-tone-or-noise-for-the-voice", gen(by_channel(H, S))),
             ("5-levels-in-18-bands", gen([{"stretches": copy.deepcopy(s["stretches"]), "stop": s["stop"]} for s in S])),
             ("6-each-features-events", gen([A.rebuilt(f) for f in F])),
             ("7-as-step-6-with-the-pitch-read-over-60-ms", gen([A.rebuilt(A.feature_events(s)) for s in W]))]
    P = T.cell_power(lr)
    rows = []
    for label, y in clips:
        M.write_wav("trial-quality-%s-step-%s.wav" % (name, label), y)
        Q = T.cell_power(y)
        m = min(P.shape[1], Q.shape[1])
        mono = y.mean(0)
        rows.append((label, distance(P[:, :m], Q[:, :m], 4), distance(P[:, :m], Q[:, :m], 1),
                     10 * np.log10((mono ** 2).mean() / (lr.mean(0) ** 2).mean()), np.abs(y).max()))
    track = [[[(r["time"], r["channels"].get("pitch"), r["channels"]["harmonicity"]) for r in s["stretches"]] for s in X] for X in (S, W)]
    return name, rows, sum(len(s["stretches"]) for s in S), sum(sum(A.count_events(f).values()) for f in F), track, (pitch_counts(S), pitch_counts(W))


if __name__ == "__main__":
    with Pool(2) as pool:
        for name, rows, readings, events, tracks, counts in pool.map(one, VOICES.items()):
            print("\n%s   (%d readings of 20 ms; %d events)" % (name, readings, events))
            print("  %-32s %22s %22s %14s %10s" % ("", "from recording, 20 ms", "from recording, 5 ms", "level, dB", "peak"))
            for label, d20, d5, lev, peak in rows:
                print("  %-32s %19.1f dB %19.1f dB %+14.1f %10.2f" % (label, d20, d5, lev, peak))
            for what, track, c in zip(("20 ms", "60 ms"), tracks, counts):
                print("  Pitch read over %s: %d of %d readings have one; %d steps of more than 10 percent; %d gaps of up to 100 ms" % (what, c[1], c[0], c[2], c[3]))
                for k, src in enumerate(track):
                    line, last = [], None
                    for t, p, h in src:
                        line.append("--" if p is None else "%d%s" % (round(p), "!" if last and abs(np.log2(p / last)) > np.log2(1.1) else ""))
                        last = p
                    print("    source %d from %.2f s: %s" % (k, src[0][0], " ".join(line)))
