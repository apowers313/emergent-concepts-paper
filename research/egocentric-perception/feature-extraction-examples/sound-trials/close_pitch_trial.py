"""A trial, not part of the page: is the Pitch reading what degrades step 4 of the quality steps?

Step 4 of sound-trials/quality_steps.py replaces the voice's own fine detail by a tone at the Pitch or by noise, with the
Pitch as the extractors read it: once every 20 ms, from those 20 ms alone.  Here the same clip is made with the
pitch followed closely instead: read at every 5 ms step from the 40 ms around it, and kept on one path from step
to step so that it cannot jump.  Everything else is as in step 4.

Prints, for the woman's first sentence and the man's third, how each Pitch agrees with the speech sounds named in
the recording's own labels (a vowel should have a Pitch, an "s" should not), and writes the new clip.

Run from the page folder:  python3 sound-trials/close_pitch_trial.py
"""
import copy
import sys
from multiprocessing import Pool

import numpy as np
from scipy import signal

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
from quality_steps import VOICES, by_channel, distance

FS = 16000
HOP = int(A.STEP * FS)
SHOULD = set("aa ae ah ao aw ax axr ay eh er ey ih ix iy ow oy uh uw l m n ng r w y el em en".split())      # sounds made with the voice
SHOULD_NOT = set("p t k f th s sh ch hh pau ssil".split())                                                  # sounds made without it


def close_pitch(x, fmin=60.0, fmax=400.0, win=0.04, jump=2.0, switch=0.35, voiced_at=0.5, band=(70.0, 1000.0), bound=0.5):
    """The pitch at every 5 ms step, 0 where there is none.  Each step compares the 23 ms that start 20 ms before
    it with the same sound up to 17 ms later (40 ms in all); the best path through the steps is then chosen, on
    which a jump of an octave costs `jump`, going between voice and no voice costs `switch`, and a step counts as
    voice only if the sound repeats better than `voiced_at`."""
    y = signal.sosfiltfilt(signal.butter(4, list(band), "bandpass", fs=FS, output="sos"), x)    # without the slow drift under the voice, which repeats at any short delay
    lo, hi = int(FS / fmax), int(FS / fmin)
    w = int(win * FS)
    n = w - hi
    S = len(x) // HOP
    lags = np.arange(lo, hi + 1)
    pad = np.concatenate([np.zeros(w // 2), y, np.zeros(w)])
    R, power = np.zeros((S, len(lags))), np.zeros(S)
    for s in range(S):
        c = s * HOP + HOP // 2
        seg = pad[c:c + n + hi]
        a = seg[:n]
        e = np.cumsum(np.concatenate([[0.0], seg ** 2]))
        R[s] = np.correlate(seg, a, "valid")[lags] / np.sqrt((a @ a) * (e[lags + n] - e[lags]) + 1e-12)
        power[s] = (pad[c:c + w] ** 2).mean()
    local = R * (1 - 0.15 * (lags - lo) / (hi - lo))                      # a little against long delays: they also fit twice the period
    local[power < 1e-3 * power.max()] = -1.0                               # 30 dB under the loudest step there is no voice to follow
    cost = jump * np.abs(np.log2(lags[:, None] / lags[None]))
    K = len(lags)
    score = np.concatenate([local[0], [voiced_at]])
    back = np.zeros((S, K + 1), int)
    for s in range(1, S):
        via = score[:K, None] - cost
        best = via.argmax(0)
        to_voiced = via[best, np.arange(K)]
        from_un = score[K] - switch
        back[s, :K] = np.where(to_voiced >= from_un, best, K)
        k = int(score[:K].argmax())
        back[s, K] = k if score[k] - switch > score[K] else K
        score = np.concatenate([np.maximum(to_voiced, from_un) + local[s], [max(score[k] - switch, score[K]) + voiced_at]])
    path = np.zeros(S, int)
    path[-1] = int(score.argmax())
    for s in range(S - 1, 0, -1):
        path[s - 1] = back[s, path[s]]
    f0 = np.zeros(S)
    for s in np.nonzero(path < K)[0]:
        k = path[s]
        a, b, c = R[s, max(k - 1, 0)], R[s, k], R[s, min(k + 1, K - 1)]
        f0[s] = FS / (lags[k] + (float(np.clip(0.5 * (a - c) / (a - 2 * b + c), -bound, bound)) if abs(a - 2 * b + c) > 1e-12 else 0.0))    # never further than half a sample from the delay chosen
    return f0


def by_step(found, S):
    """The Pitch of the readings at every 5 ms step, 0 where none was emitted."""
    f0 = np.zeros(S)
    for src in found:
        recs = src["stretches"]
        for i, r in enumerate(recs):
            s0 = int(round(r["time"] / A.STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else src["stop"]) / A.STEP)), S)
            f0[s0:s1] = r["channels"].get("pitch") or 0.0
    return f0


def with_pitch(found, f0):
    """The same readings with the Pitch taken from f0, step by step.  A reading counts as voiced if half its steps
    are.  A reading that had no Pitch of its own borrows, from the nearest reading that had one, the share of
    each band that follows the Pitch."""
    out = []
    for src in found:
        recs = copy.deepcopy(src["stretches"])
        had = [i for i, r in enumerate(recs) if "follows" in r["channels"]]
        shares = {i: recs[i]["channels"]["follows"] for i in had}
        for i, r in enumerate(recs):
            ch = r["channels"]
            s0 = int(round(r["time"] / A.STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else src["stop"]) / A.STEP)), len(f0))
            p = f0[s0:s1]
            on = np.nonzero(p > 0)[0]
            if len(p) and 2 * len(on) >= len(p):
                ch["pitch"] = p[on[np.abs(np.arange(len(p))[:, None] - on[None]).argmin(1)]]
                if i not in shares:
                    if had:
                        ch["follows"] = shares[min(had, key=lambda j: abs(j - i))]
                    else:
                        ch["harmonicity"] = 1.0
            else:
                ch.pop("pitch", None)
                ch.pop("follows", None)
        out.append({"stretches": recs, "stop": src["stop"]})
    return out


def agreement(f0, phones, held, delay=0.004):
    """Share of the time inside voiced speech sounds that has a Pitch, and inside unvoiced ones and pauses.
    Only steps that some source holds are counted for the voiced sounds."""
    t = (np.arange(len(f0)) + 0.5) * A.STEP - delay
    kind = np.zeros(len(f0), int)
    for a, b, p in phones:
        kind[(t >= a) & (t < b)] = 1 if p in SHOULD else 2 if p in SHOULD_NOT else 0
    return (f0[(kind == 1) & held] > 0).mean(), (f0[kind == 2] > 0).mean()


def jumps(f0):
    a, b = f0[:-1], f0[1:]
    both = (a > 0) & (b > 0)
    return int((np.abs(np.log2(b[both] / a[both])) > np.log2(1.1)).sum())


def one(item):
    name, (voice, n) = item
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    S = A.follow(H)
    found = by_channel(H, S)
    steps = lr.shape[1] // HOP
    held = np.zeros(steps, bool)
    for src in H.sources:
        held[src["start"]:src["stop"]] = True
    read = by_step(found, steps)
    close = close_pitch(lr.mean(0))
    new = with_pitch(found, close)
    y = A.generate(new, dur, A.OWN_MOVES)
    M.write_wav("trial-quality-%s-step-4-with-the-pitch-followed-closely.wav" % name, y)
    old = A.generate(found, dur, A.OWN_MOVES)
    P = T.cell_power(lr)
    both = (read > 0) & (close > 0)
    off = np.abs(read[both] / close[both] - 1)
    lines = ["", name]
    for label, f0 in (("as the extractors read it, every 20 ms", read), ("followed closely, every 5 ms", close)):
        v, u = agreement(f0, phones, held)
        lines.append("  %-40s Pitch in %3.0f%% of voiced speech sounds, in %3.0f%% of unvoiced ones and pauses; %2d jumps of more than 10 percent; lowest %3.0f Hz"
                     % (label, 100 * v, 100 * u, jumps(f0), f0[f0 > 0].min()))
    lines.append("  where both have a Pitch: the extractors' is more than 5 percent off in %.0f%% of steps, more than 10 percent off in %.0f%%"
                 % (100 * (off > 0.05).mean(), 100 * (off > 0.10).mean()))
    lines.append("  readings given a Pitch in the new clip: %d of %d (the extractors gave %d)"
                 % (sum("pitch" in r["channels"] for s in new for r in s["stretches"]), sum(len(s["stretches"]) for s in new),
                    sum("pitch" in r["channels"] for s in found for r in s["stretches"])))
    for label, z in (("step 4", old), ("step 4 with the pitch followed closely", y)):
        Q = T.cell_power(z)
        m = min(P.shape[1], Q.shape[1])
        lines.append("  %-40s from recording %.1f dB; level %+.1f dB; peak %.2f"
                     % (label, distance(P[:, :m], Q[:, :m], 4), 10 * np.log10((z.mean(0) ** 2).mean() / (lr.mean(0) ** 2).mean()), np.abs(z).max()))
    row = lambda f0: " ".join("--" if v == 0 else "%d" % round(v) for v in f0[::4])
    lines.append("  every 20 ms, extractors:      " + row(read))
    lines.append("  every 20 ms, followed closely: " + row(close))
    lines.append("  speech sounds: " + "  ".join("%s@%.2f" % (p, a) for a, _, p in phones))
    return "\n".join(lines)


if __name__ == "__main__":
    with Pool(2) as pool:
        for text in pool.map(one, VOICES.items()):
            print(text)
