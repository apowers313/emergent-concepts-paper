"""A check, not part of the page: where does a generated clip differ from its recording in ways a listener could hear?

Nothing here uses the feature extractors or the simulated ear.  The recording and the clip are both split
into 22 third-octave bands from 50 to 7,900 Hz (zero phase, so nothing is delayed), and compared six ways:

  level        the power of each band, and of each octave, averaged over a time that fits its width
               (16 divided by the width: 15 ms at the top, 60 ms at 1,000 Hz, half a second at 100 Hz), so that
               two noises that differ only by chance read alike.  Counted from 3 dB.
  tones        narrow lines in the spectrum (14 dB above the quiet quarter of the spectrum around them), read
               from 128 ms under 800 Hz and from 32 ms above, each frame as the mean of two looks a whole window
               apart, so that a chance peak of noise is not taken for a line.  A line counts as one the other side
               lacks when the other side has no line within 1.5% of it holding a quarter of its power; a weaker line
               there is a matter of level.  Counted when 3 tenths of a band's power is lines the other lacks.
  pulses       how peaked the envelope of each octave from 800 Hz is over 60 ms: 2 for noise, more for separate
               pulses.  Counted from a factor of 1.74.
  repeating    how alike the sound is to itself one period on, octave by octave: the wave under 800 Hz, the
               envelope above.  1 for a tone or a voice, about 0.3 for noise.  Counted from 0.25.
  fluttering   how deeply each band's envelope moves 16 to 64 times a second, and 64 to 256 times a second,
               as a share of its level.  Counted from 5 dB.
  starts       at each sudden start of the recording: how fast the clip comes on, and how high.
And apart from those, because the clips of the real places leave direction out on purpose:
  between the ears   the level difference between the two ears, octave by octave.  Counted from 2 dB.

Run from the page folder:
  python3 sound-trials/differences_a_listener_could_hear.py selfcheck
  python3 sound-trials/differences_a_listener_could_hear.py find <sound> [clip number] [how many]
  python3 sound-trials/differences_a_listener_could_hear.py all [clip number]           every sound, the sums only
  python3 sound-trials/differences_a_listener_could_hear.py through <sound> <clip number> [how many]
                                                        each difference of that clip, in every clip of the sound
"""
import glob
import os
import sys
from multiprocessing import Pool

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy import ndimage as ndi
from scipy import signal

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import make_audio_examples as M
import make_audio_tests as T

FS, HOP = 16000, 80
STEP = HOP / FS
EDGES = 50.0 * 2 ** (np.arange(23) / 3)
EDGES[-1] = 7900.0
NB = 22
WIDTH = np.diff(EDGES)
T3 = np.clip(16.0 / WIDTH, 0.015, 0.5)
GROUPS = [(3 + 3 * g, 6 + 3 * g) for g in range(6)]            # the six octaves from 100 to 6,400 Hz, as third-octave bands
T8 = np.clip(16.0 / np.array([EDGES[b] - EDGES[a] for a, b in GROUPS]), 0.015, 0.5)
SOUNDS = ["made-up-hum", "made-up-whistle", "made-up-hiss", "made-up-knocks", "forest-with-birds-from-switch-on",
          "rain-on-a-roof-from-switch-on", "workshop-from-switch-on", "stairwell-from-switch-on",
          "kitchen-dishes-from-switch-on", "city-street-from-switch-on", "woman-sentence-1", "man-sentence-3"]
ZONES = [(2048, 320, lambda lo: lo < 799), (512, 160, lambda lo: lo >= 799)]     # window, hop, which bands
LOW500 = signal.butter(4, 500.0, "low", fs=FS, output="sos")
LOW400 = signal.butter(4, 400.0, "low", fs=FS, output="sos")
RATES = [((16.0, 64.0), 252.0), ((64.0, 256.0), 1008.0)]       # flutter rates, and the lowest band wide enough to carry them
FLUTTER_MS, FLUTTER_DT = (250, 60), 0.01                       # over how long each rate is read, and how often
DB = lambda p: 10 * np.log10(np.maximum(p, 1e-9)) + 93.0        # nothing is shown under 3 dB
QUIET = 10 ** ((M.FLOOR_DB - 93.0) / 10)                          # the simulated ear counts a channel under 32 dB as silent


def clip_file(sound, number):
    found = glob.glob(os.path.join(M.SND, "trial-steps-%s-%s-*.wav" % (sound, number)))
    assert len(found) == 1, (sound, number, found)
    return found[0]


def clip_numbers(sound):
    names = [os.path.basename(p)[len("trial-steps-%s-" % sound):] for p in glob.glob(os.path.join(M.SND, "trial-steps-%s-*.wav" % sound))]
    nums = sorted({n.split("-")[0] for n in names if n[0].isdigit()}, key=lambda s: (int("".join(c for c in s if c.isdigit())), s))
    return [n for n in nums if n != "1"]


def bank(x):
    out = np.empty((x.shape[0], NB, x.shape[1]))
    for k in range(NB):
        sos = signal.butter(4, [EDGES[k], EDGES[k + 1]], "bandpass", fs=FS, output="sos")
        out[:, k] = signal.sosfiltfilt(sos, x, axis=1)
    return out


def pooled(sq, seconds, hop=HOP):
    return ndi.uniform_filter1d(sq, max(1, int(round(seconds * FS))), axis=-1, mode="constant")[..., hop // 2::hop]


def best_repeat(s, lag0, lag1, size, envelope):
    """For a signal at 4,000 samples a second: at every 5 ms, the best likeness of `size` seconds of it to itself
    between lag0 and lag1 later.  A steady envelope counts as 1."""
    n, hop = int(round(size * 4000)), 20
    F = sliding_window_view(np.pad(s, (n // 2, n)), n)[::hop][:len(s) // hop]
    best = np.full(len(F), -1.0)
    for lag in range(int(round(lag0 * 4000)), int(round(lag1 * 4000)) + 1):
        a, b = F[:, :n - lag], F[:, lag:]
        a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
        best = np.maximum(best, (a * b).sum(1) / (np.sqrt((a * a).sum(1) * (b * b).sum(1)) + 1e-30))
    if envelope:
        best = np.where(F.std(1) < 0.1 * F.mean(1), 1.0, best)
    return np.clip(best, 0.0, 1.0)


def repeating(B):
    S = B.shape[2] // HOP
    out = np.zeros((6, S))
    for g, (a, b) in enumerate(GROUPS):
        lo, width = EDGES[a], EDGES[b] - EDGES[a]
        acc, tot = np.zeros(S), np.zeros(S)
        for ear in range(B.shape[0]):
            w = B[ear, a:b].sum(0)
            if lo >= 799:
                s, lag0 = signal.sosfiltfilt(LOW500, np.abs(signal.hilbert(w))), 0.002
            else:
                s, lag0 = w, max(0.002, 2.0 / width)
            r = best_repeat(s[::4], lag0, lag0 + 0.016, max(0.04, 2 * (lag0 + 0.016), 16.0 / width), lo >= 799)[:S]
            p = pooled(w ** 2, 0.04)[:S]
            acc[:len(r)] += r * p[:len(r)]
            tot[:len(r)] += p[:len(r)]
        out[g] = acc / (tot + 1e-30)
    return out


def lines(x, win, hop):
    """Frames by bins: the power, which bins are the top of a narrow line, the power in the 5 bins around, and the
    line's frequency."""
    # Two looks at every frame, half a window before it and half a window after, so that their windows do not overlap:
    # every sound is looked at at least twice, whether its two ears are alike or not, and a chance peak of one look
    # does not pass for a line.
    h = win // 2
    looks = (np.pad(x, ((0, 0), (h, 0)))[:, :x.shape[1]], np.pad(x, ((0, 0), (0, h)))[:, h:])
    S = np.mean([np.abs(signal.stft(y, FS, "hann", nperseg=win, noverlap=win - hop, boundary="zeros")[2]) ** 2
                 for y in looks], axis=(0, 1)).T
    lo, hi = int(np.ceil(100.0 * win / FS)), int(6400.0 * win / FS)      # a clip has nothing outside 100 to 6,400 Hz: the quiet around a
    base = np.full(S.shape, np.inf)                                        # line is looked for inside that range only
    base[:, lo:hi + 1] = ndi.percentile_filter(S[:, lo:hi + 1], 25, size=(1, 17), mode="reflect")
    top = (S >= ndi.maximum_filter1d(S, 5, axis=1)) & (S >= 25 * base) & (S > 0)
    top[:, :2] = top[:, -2:] = False
    lg = np.log(S + 1e-30)
    a, b, c = np.roll(lg, 1, 1), lg, np.roll(lg, -1, 1)
    freq = (np.arange(S.shape[1])[None] + np.clip(0.5 * (a - c) / np.minimum(a - 2 * b + c, -1e-9), -0.5, 0.5)) * FS / win
    return S, top, ndi.uniform_filter1d(S, 5, axis=1) * 5, freq


def fluttering(B):
    env = np.sqrt((np.abs(signal.hilbert(B, axis=-1)) ** 2).mean(0))
    env = np.maximum(signal.sosfiltfilt(LOW400, env, axis=-1)[:, ::16], 0.0)             # 1,000 a second
    out, levels = [], []
    for ((r0, r1), _), size in zip(RATES, FLUTTER_MS):
        bp = signal.sosfiltfilt(signal.butter(2, [r0, r1], "bandpass", fs=1000, output="sos"), env, axis=-1)
        mean = ndi.uniform_filter1d(env, size, axis=-1, mode="constant")[:, 5::10]
        out.append(np.sqrt(np.maximum(ndi.uniform_filter1d(bp ** 2, size, axis=-1, mode="constant")[:, 5::10], 0.0)) / (mean + 1e-30))
        levels.append(mean ** 2)
    return np.array(out), np.array(levels)


def peaked(B):
    """Is an octave made of separate pulses, or of noise?  Over 60 ms, every 10 ms, for the three octaves from 800 Hz:
    the mean fourth power of the envelope over the square of its mean square.  1 for a steady tone, 2 for noise,
    more for separate pulses."""
    out = []
    for a, b in GROUPS[3:]:
        e2 = (np.abs(signal.hilbert(B[:, a:b].sum(1), axis=-1)) ** 2).mean(0)
        m2, m4 = (ndi.uniform_filter1d(v, 960, mode="constant")[80::160] for v in (e2, e2 ** 2))
        out.append(m4 / (m2 ** 2 + 1e-30))
    return np.array(out)


def picture(x):
    """Everything that is compared, for one clip of two ears."""
    B = bank(x)
    sq = B ** 2
    pic = {"level3": np.stack([pooled(sq[:, k], T3[k]).mean(0) for k in range(NB)]),
           "level8": np.stack([sum(pooled(sq[:, k], T8[g]).mean(0) for k in range(a, b)) for g, (a, b) in enumerate(GROUPS)]),
           "ears8": np.stack([sum(pooled(sq[:, k], 0.2) for k in range(a, b)) for a, b in GROUPS], 1),
           "repeating": repeating(B), "peaked": peaked(B), "lines": [lines(x, win, hop) for win, hop, _ in ZONES]}
    pic["flutter"], pic["flutter_level"] = fluttering(B)
    hi = signal.sosfiltfilt(signal.butter(4, 2000.0, "high", fs=FS, output="sos"), x.mean(0))
    pic["fast"] = ndi.uniform_filter1d(hi ** 2, 16)
    return pic


def tones(rec, got):
    """Band by band and frame by frame: the share of the recording's power that is lines the clip lacks, and the
    share of the clip's power that is lines the recording lacks.  Also the lines themselves."""
    out = []
    for z, (win, hop, mine) in enumerate(ZONES):
        (Sr, topr, pr, fr), (Sc, topc, pc, fc) = rec["lines"][z], got["lines"][z]
        n = min(len(Sr), len(Sc))
        f = np.arange(Sr.shape[1]) * FS / win
        band = np.searchsorted(EDGES, f, "right") - 1
        rows = [k for k in range(3, 21) if mine(EDGES[k])]
        tol = lambda x: max(0.015 * x, 0.35 * FS / win)
        lost, added, power_r, power_c = (np.zeros((len(rows), n)) for _ in range(4))
        missing, extra = [], []
        for t in range(n):
            for k, r in enumerate(rows):
                power_r[k, t], power_c[k, t] = Sr[t, band == r].sum(), Sc[t, band == r].sum()
            for (Sa, topa, pa, fa, Sb, topb, pb, fb, acc, keep) in ((Sr, topr, pr, fr, Sc, topc, pc, fc, lost, missing),
                                                                     (Sc, topc, pc, fc, Sr, topr, pr, fr, added, extra)):
                near = [(fb[u, j], pb[u, j]) for u in range(max(0, t - 1), min(n, t + 2)) for j in np.nonzero(topb[u])[0]]
                for i in np.nonzero(topa[t])[0]:
                    if band[i] not in rows:
                        continue
                    x, p = fa[t, i], pa[t, i]
                    same = max([q for y, q in near if abs(y - x) <= tol(x)], default=0.0)
                    if same < 0.25 * p:                 # the other side has no line there; a weaker line is a matter of level
                        acc[rows.index(band[i]), t] += p
                        keep.append((t * hop / FS, x, p))
        share = lambda acc, power: ndi.uniform_filter1d(np.clip(acc / (power + 1e-30), 0, 1), 3, axis=1, mode="nearest")
        out.append({"rows": rows, "dt": hop / FS, "lost": share(lost, power_r), "added": share(added, power_c),
                    "power_r": power_r * 2 / 1.5, "power_c": power_c * 2 / 1.5,     # as the power of the wave: the window spreads a line over 1.5 bins
                    "missing": missing, "extra": extra})
    return out


def loudness(level, top, dt=STEP):
    """How much a difference counts: by the loudest that its band gets within a tenth of a second of it, so that a hole
    in a loud sound counts as a fault of the loud sound.  1 at the level of the recording's loudest band, and half
    for every 10 dB under it."""
    near = ndi.maximum_filter1d(level, 2 * int(round(0.1 / dt)) + 1, axis=-1, mode="nearest")
    return np.minimum(1.0, (np.maximum(near, 1e-30) / top) ** 0.30103)


def at(a, dt, n):
    """A picture made every 5 ms, read at every `dt` seconds."""
    return a[..., np.minimum((np.arange(n) * dt / STEP).astype(int), a.shape[-1] - 1)]


def hz(lo, hi):
    return "%s to %s Hz" % ("{:,.0f}".format(lo), "{:,.0f}".format(hi))


def regions(kind, E, W, dt, row_hz, say, guard=0.15, least=0.02, apart=0):
    """Stretches of time and neighboring bands where the difference stays over its count, one sign at a time.
    Nothing is counted within `guard` seconds of either end, where the bands ring from the cut, and nothing that
    scores under `least`."""
    out = []
    E, apart = E.copy(), np.broadcast_to(apart, E.shape)
    for k, g in enumerate(np.broadcast_to(guard, (len(E),))):
        n = int(round(g / dt))
        E[k, :n] = E[k, E.shape[1] - n:] = 0
    for sign, word in ((-1, 0), (1, 1)):
        mask = (E * sign > 0)
        lab, n = np.zeros(E.shape, int), 0
        for c in np.unique(apart):                         # what the simulated ear does not take in is kept apart from what it does
            more, m = ndi.label(mask & (apart == c))
            lab, n = lab + np.where(more > 0, more + n, 0), n + m
        for i, sl in enumerate(ndi.find_objects(lab), 1):
            cells = lab[sl] == i
            score = float((np.abs(E[sl]) * W[sl] * cells).sum() * dt)
            if score < least or (sl[1].stop - sl[1].start) * dt < 0.015:
                continue
            rows = (sl[0].start, sl[0].stop - 1)
            out.append({"kind": kind[word], "score": score, "t0": sl[1].start * dt, "t1": sl[1].stop * dt,
                        "hz": (row_hz[rows[0]][0], row_hz[rows[1]][1]), "dt": dt, "apart": int(apart[sl][cells][0]),
                        "say": say(sl, cells, sign)})
    return out


def compare(rec, got):
    """Every difference between a recording's picture and a clip's, as a list, biggest first; and the difference
    between the ears apart."""
    S = min(rec["level3"].shape[1], got["level3"].shape[1])
    L3r, L3c = rec["level3"][:, :S], got["level3"][:, :S]
    top = np.percentile(L3r, 95, axis=1)
    floor3 = np.maximum(top * 10 ** -4.5, top[3:21].max() * 1e-6)
    loudest = top[3:21].max()
    out = []
    mean = lambda a, sl, cells: float((a[sl] * cells).sum() / cells.sum())

    # level, in third-octave bands and in octaves
    views = [(3.0 * np.sqrt(np.maximum(1.0, 16.0 / (WIDTH * T3))), L3r, L3c, floor3, [(EDGES[k], EDGES[k + 1]) for k in range(NB)]),
             (3.0, rec["level8"][:, :S], got["level8"][:, :S], np.array([floor3[a:b].sum() for a, b in GROUPS]),
              [(EDGES[a], EDGES[b]) for a, b in GROUPS])]
    for count, R, C, fl, row_hz in views:                  # a band too narrow to be averaged for long enough is counted from more than 3 dB
        count = np.broadcast_to(count, (len(row_hz),))[:, None]
        d = 10 * np.log10((C + fl[:, None]) / (R + fl[:, None]))
        E = np.sign(d) * np.maximum(np.abs(d) - count, 0.0) / count
        wide = 3 if len(row_hz) == 6 else 1
        W = loudness(np.maximum(R, C), loudest * wide)

        def say(sl, cells, sign, R=R, C=C, d=d):
            i, j = np.unravel_index(np.argmax(np.abs(d[sl]) * cells), cells.shape)
            return "recording %2.0f dB, clip %2.0f dB; where furthest apart %2.0f and %2.0f dB" % (DB(mean(R, sl, cells)), DB(mean(C, sl, cells)), DB(R[sl][i, j]), DB(C[sl][i, j]))
        inside = np.array([lo >= 99 and hi <= 6401 for lo, hi in row_hz])[:, None]
        apart = np.where(inside, np.where(np.maximum(R, C) < QUIET * wide, 1, 0), 2)       # 1: under the ear's threshold; 2: outside its range
        found = regions(("quieter than the recording", "louder than the recording"), E, W, STEP, row_hz, say, guard=T3 if len(row_hz) == NB else T8, apart=apart)
        for r in found:
            r["view"] = len(row_hz)
        out += found

    # tones
    tn = tones(rec, got)
    for z in tn:
        rows, dt, n = z["rows"], z["dt"], z["lost"].shape[1]
        row_hz = [(EDGES[k], EDGES[k + 1]) for k in rows]
        for key, power, words, lst in (("lost", z["power_r"], ("tones the clip lacks", ""), z["missing"]),
                                       ("added", z["power_c"], ("", "tones the recording lacks"), z["extra"])):
            fl = floor3[rows][:, None]
            share = z[key]
            E = np.maximum(share - 0.3, 0.0) / 0.3 * (power > np.maximum(fl, QUIET)) * (-1 if key == "lost" else 1)
            W = loudness(power, loudest, dt)

            def say(sl, cells, sign, share=share, lst=lst, dt=dt, row_hz=row_hz, key=key):
                t0, t1, f0, f1 = sl[1].start * dt, sl[1].stop * dt, row_hz[sl[0].start][0], row_hz[sl[0].stop - 1][1]
                near = [(x, p) for t, x, p in lst if t0 - dt <= t <= t1 + dt and f0 <= x <= f1]
                strong = sorted(near, key=lambda v: -v[1])[:40]
                lo, hi = (min(x for x, _ in strong), max(x for x, _ in strong)) if strong else (0, 0)
                return "%2.0f%% of the %s power there; strongest between %s" % (100 * mean(share, sl, cells), "recording's" if key == "lost" else "clip's", hz(lo, hi))
            out += regions(words, E, W, dt, row_hz, say)

    # repeating
    R, C = rec["repeating"][:, :S], got["repeating"][:, :S]
    fl8 = np.array([floor3[a:b].sum() for a, b in GROUPS])[:, None]
    L8r, L8c = rec["level8"][:, :S], got["level8"][:, :S]
    d = C - R
    E = np.sign(d) * np.maximum(np.abs(d) - 0.25, 0.0) / 0.25 * ((L8r > np.maximum(10 * fl8, 3 * QUIET)) & (L8c > np.maximum(10 * fl8, 3 * QUIET)))
    W = loudness(np.maximum(L8r, L8c), 3 * loudest)
    say = lambda sl, cells, sign: "likeness to itself one period on: recording %.2f, clip %.2f" % (mean(R, sl, cells), mean(C, sl, cells))
    out += regions(("repeats less than the recording (more like noise)", "repeats more than the recording (more like a tone)"), E, W, STEP,
                   [(EDGES[a], EDGES[b]) for a, b in GROUPS], say)

    # separate pulses or noise
    n = min(rec["peaked"].shape[1], got["peaked"].shape[1], S // 2)
    R, C = rec["peaked"][:, :n], got["peaked"][:, :n]
    lr, lc = L8r[3:, ::2][:, :n], L8c[3:, ::2][:, :n]
    need = np.maximum(10 * fl8[3:], 3 * QUIET)
    d = np.log2(np.maximum(C, 1.0) / np.maximum(R, 1.0))
    E = np.sign(d) * np.maximum(np.abs(d) - 0.8, 0.0) / 0.8 * ((lr > need) & (lc > need))
    W = loudness(np.maximum(lr, lc), 3 * loudest, 0.01)
    say = lambda sl, cells, sign, R=R, C=C: "peakedness of the envelope (noise 2, separate pulses more): recording %.1f, clip %.1f" % (mean(R, sl, cells), mean(C, sl, cells))
    out += regions(("pulses less sharp than the recording's", "pulses sharper than the recording's"), E, W, 0.01,
                   [(EDGES[a], EDGES[b]) for a, b in GROUPS[3:]], say)

    # fluttering
    n = min(rec["flutter"].shape[2], got["flutter"].shape[2])
    for i, ((r0, r1), lowest) in enumerate(RATES):
        rows = [k for k in range(3, 21) if EDGES[k] >= lowest - 1]
        R, C = rec["flutter"][i][rows, :n], got["flutter"][i][rows, :n]
        lr, lc = rec["flutter_level"][i][rows, :n], got["flutter_level"][i][rows, :n]
        fl = np.maximum(np.percentile(lr, 95, axis=1)[:, None] * 10 ** -3.0, 2 * QUIET)
        d = 20 * np.log10((C + 0.03) / (R + 0.03))
        E = np.sign(d) * np.maximum(np.abs(d) - 5.0, 0.0) / 5.0 * ((lr > fl) & (lc > fl))
        W = loudness(np.maximum(lr, lc), np.percentile(rec["flutter_level"][i][3:21], 95, axis=1).max(), FLUTTER_DT)
        say = lambda sl, cells, sign, R=R, C=C: "depth as a share of the level: recording %.2f, clip %.2f" % (mean(R, sl, cells), mean(C, sl, cells))
        out += regions(("flutters less than the recording, %d to %d times a second" % (r0, r1), "flutters more than the recording, %d to %d times a second" % (r0, r1)),
                       E, W, FLUTTER_DT, [(EDGES[k], EDGES[k + 1]) for k in rows], say)

    # starts
    fr, fc = rec["fast"], got["fast"]
    m = min(len(fr), len(fc))
    fr, fc = fr[:m], fc[:m]
    before = ndi.uniform_filter1d(fr, 480, origin=239, mode="constant")              # the 30 ms before
    cand = np.nonzero((fr > 16 * (before + fr.max() * 1e-5)) & (fr > fr.max() * 1e-2) & (fr >= ndi.maximum_filter1d(fr, 1601)))[0]
    for k in cand:
        a, b = max(0, k - 800), min(m, k + 480)

        def rise(e, peak):
            seg = e[a:peak + 1]
            lo, hi = np.nonzero(seg < 0.1 * e[peak])[0], np.nonzero(seg >= 0.9 * e[peak])[0]
            return (hi[0] - (lo[-1] if len(lo) else 0)) / FS * 1000
        kc = a + int(np.argmax(fc[a:b]))
        r_ms, c_ms, dlev = rise(fr, k), rise(fc, kc), 10 * np.log10((fc[kc] + fr.max() * 1e-4) / fr[k])
        excess = max(abs(np.log2(max(c_ms, 0.5) / max(r_ms, 0.5))) - 1.0, 0.0) + max(abs(dlev) - 4.0, 0.0) / 4.0
        if excess > 0:
            out.append({"kind": "a sudden start comes on differently", "score": 0.05 * excess * float((fr[k] / fr.max()) ** 0.30103), "t0": k / FS, "t1": k / FS + 0.02, "hz": (2000.0, 7900.0),
                        "say": "above 2,000 Hz: recording up in %.1f ms, clip in %.1f ms; top of the clip %+.0f dB against the recording's, %+.0f ms"
                               % (r_ms, c_ms, dlev, (kc - k) / FS * 1000)})

    # between the ears, apart
    er, ec = rec["ears8"][:, :, :S], got["ears8"][:, :, :S]
    ild = lambda e: 10 * np.log10((e[1] + fl8 * 0.1) / (e[0] + fl8 * 0.1))
    d = ild(ec) - ild(er)
    loud = (er.mean(0) > 10 * fl8) & (ec.mean(0) > 10 * fl8)
    ears = {"share_of_time_over_2_db": float((np.abs(d) > 2.0)[loud].mean()) if loud.any() else 0.0,
            "rms_db": float(np.sqrt((d[loud] ** 2).mean())) if loud.any() else 0.0,
            "recording_rms_db": float(np.sqrt((ild(er)[loud] ** 2).mean())) if loud.any() else 0.0}
    return sorted(out, key=lambda r: -r["score"]), ears


APART = ["", "under the ear's threshold", "outside the ear's range"]
KINDS = ["quieter than the recording", "louder than the recording", "tones the clip lacks", "tones the recording lacks",
         "repeats less", "repeats more", "pulses less sharp", "pulses sharper", "flutters less", "flutters more", "a sudden start"]


def sums(found):
    """The sum of the scores by kind, with the differences outside the simulated ear's range apart."""
    out = dict.fromkeys(KINDS + APART[1:], 0.0)
    for r in found:
        key = APART[r["apart"]] if r.get("apart") else next(k for k in KINDS if r["kind"].startswith(k))
        if r.get("view") == 6:
            continue                                   # the octave view repeats the third-octave view: listed, not summed
        out[key] += r["score"]
    return out


def show(found, many):
    for r in found[:many]:
        print("  %6.2f to %5.2f s  %-18s %-52s %s   [%.2f]%s"
              % (r["t0"], r["t1"], hz(*r["hz"]), r["kind"], r["say"], r["score"], ("  (%s)" % APART[r["apart"]]) if r.get("apart") else ""))


def load(sound, number):
    return T.read_wav(clip_file(sound, number))[0]


def one(job):
    sound, number = job
    try:
        found, ears = compare(picture(load(sound, "1")), picture(load(sound, number)))
    except AssertionError:
        return sound, None, None
    return sound, sums(found), ears


def every(number):
    with Pool(len(SOUNDS)) as pool:
        res = pool.map(one, [(s, number) for s in SOUNDS], chunksize=1)
    cols = KINDS + APART[1:]
    print("clip %s against the recording: the sum of the scores of every difference, by kind" % number)
    print("%-36s %s %8s   %s" % ("", " ".join("%9s" % c.replace(" than the recording", "").replace("tones the ", "").replace("the ear's ", "").replace("a sudden ", "")[:9] for c in cols), "audible", "between the ears: rms dB off (recording's own)"))
    for sound, s, ears in res:
        if s is None:
            print("%-36s no clip %s" % (sound, number))
            continue
        print("%-36s %s %8.2f   %.1f (%.1f)" % (sound, " ".join("%9.2f" % s[c] for c in cols), sum(s[c] for c in KINDS), ears["rms_db"], ears["recording_rms_db"]))


def find(sound, number, many, t0=0.0, t1=1e9):
    found, ears = compare(picture(load(sound, "1")), picture(load(sound, number)))
    found = [r for r in found if r["t0"] < t1 and r["t1"] > t0]
    print("%s, clip %s against the recording" % (sound, number))
    s = sums(found)
    print("  sums by kind: " + "; ".join("%s %.2f" % (k, v) for k, v in s.items() if v >= 0.005))
    print("  between the ears: %.1f dB off rms where the recording's own difference is %.1f dB rms; over 2 dB off %d%% of the time"
          % (ears["rms_db"], ears["recording_rms_db"], 100 * ears["share_of_time_over_2_db"]))
    show(found, many)


def through(sound, number, many):
    """Each of the biggest differences of one clip: is it there in every other clip of the sound?"""
    rec = picture(load(sound, "1"))
    mine, _ = compare(rec, picture(load(sound, number)))
    mine = [r for r in mine if r.get("view") != 6 and not r.get("apart")][:many]
    others = {}
    for n in clip_numbers(sound):
        others[n] = compare(rec, picture(load(sound, n)))[0]
    print("%s: the %d biggest differences of clip %s, and the score that each other clip has for the same kind in the same time and bands" % (sound, len(mine), number))
    print("  %-74s %s" % ("", " ".join("%5s" % n for n in others)))
    for r in mine:
        row = []
        for n, found in others.items():
            tot = 0.0
            for q in found:
                if q["kind"] == r["kind"] and q.get("view") != 6 and q["t0"] < r["t1"] and q["t1"] > r["t0"] and q["hz"][0] < r["hz"][1] and q["hz"][1] > r["hz"][0]:
                    tot += q["score"] * (min(q["t1"], r["t1"]) - max(q["t0"], r["t0"])) / (q["t1"] - q["t0"])
            row.append(tot)
        print("  %5.2f-%5.2f s %-17s %-36s %s" % (r["t0"], r["t1"], hz(*r["hz"]), r["kind"][:36], " ".join("%5.2f" % v for v in row)))


def selfcheck():
    """Two sounds that differ only by chance must come out alike; a tone turned to noise and a 40 ms gap must not.
    One ear copied into both, or the same sound louder, holds no tones the other lacks; a tone that jumps, a tone that
    glides and short tones are still found."""
    rng = np.random.default_rng(1)
    n = 3 * FS
    t = np.arange(n) / FS
    shape = signal.butter(2, [300.0, 5000.0], "bandpass", fs=FS, output="sos")
    swell = 0.6 + 0.4 * np.sin(2 * np.pi * 2 * t)
    noise = lambda: np.tile(0.1 * swell * signal.sosfilt(shape, rng.standard_normal(n)), (2, 1))
    f0 = 140 * 2 ** (0.2 * np.sin(2 * np.pi * 1.5 * t))
    ph = 2 * np.pi * np.cumsum(f0) / FS
    voice = lambda late=0: np.tile(np.roll(0.02 * sum(np.cos(k * ph) / k ** 0.5 for k in range(1, 30)), late), (2, 1))
    a = noise()
    gap = a.copy()
    gap[:, FS:FS + 640] = 0
    v = voice()
    hiss = v.copy()
    band = signal.butter(4, [1600.0, 6400.0], "bandpass", fs=FS, output="sos")
    part = signal.sosfiltfilt(band, v, axis=1)
    fake = signal.sosfiltfilt(band, rng.standard_normal((1, n)), axis=1)
    hiss = v - part + fake * np.sqrt((part ** 2).mean() / (fake ** 2).mean())
    tests = [("noise against other noise of the same kind", a, noise(), 0.15, None),
             ("a voice-like tone against the same 3 ms later", v, voice(48), 0.2, None),
             ("noise with a 40 ms gap at 1.0 s", a, gap, None, "quieter"),
             ("a voice-like tone with 1,600 to 6,400 Hz made from noise", v, hiss, None, "repeats less")]
    for what, x, y, most, must in tests:
        found, _ = compare(picture(x), picture(y))
        tot = sum(sums(found).values())
        print("%-58s sum %.2f" % (what, tot))
        show(found, 6)
        print('   ', {k: round(v, 2) for k, v in sums(found).items() if v > 0.004})
        if most is not None:
            assert tot < most, what
        else:
            assert tot > 1.0 and any(r["kind"].startswith(must) and r["score"] > 1 for r in found), what

    both = lambda w: np.tile(w, (2, 1))
    TONES = ("tones the clip lacks", "tones the recording lacks")

    def run(what, x, y):
        s = sums(compare(picture(x), picture(y))[0])
        print("%-58s %s" % (what, {k: round(v, 2) for k, v in s.items() if v > 0.004}))
        return s
    rec = load("rain-on-a-roof-from-switch-on", "1")
    s = run("the rain on a roof, its left ear in both, against itself", rec, both(rec[0]))
    assert s[TONES[0]] + s[TONES[1]] < 0.15, "one ear in both"
    hum = both(0.05 * sum(np.cos(2 * np.pi * 200 * k * t) / k for k in range(1, 11)))
    s = run("a hum at 200 Hz against itself 3 dB louder", hum, hum * 10 ** (3 / 20))
    assert all(v == 0 for k, v in s.items() if k != "louder than the recording"), "louder hum, 3 dB"
    s = run("a hum at 200 Hz against itself 4 dB louder", hum, hum * 10 ** (4 / 20))
    assert s[TONES[0]] == s[TONES[1]] == 0 and s["louder than the recording"] > 1, "louder hum, 4 dB"

    def like(lo, hi, x):
        w = signal.sosfiltfilt(signal.butter(4, [lo, hi], "bandpass", fs=FS, output="sos"), rng.standard_normal(n))
        return w * np.sqrt((x ** 2).mean() / (w ** 2).mean())
    jump = 0.1 * np.sin(2 * np.pi * np.cumsum(np.where((t // 0.03) % 2 == 0, 1100.0, 1400.0)) / FS)
    glide = 0.1 * np.sin(2 * np.pi * np.cumsum(1500 * 2 ** ((t % 0.25) / 0.25)) / FS)
    soft = 0.003 * signal.sosfilt(signal.butter(2, [100.0, 6000.0], "bandpass", fs=FS, output="sos"), rng.standard_normal(n))
    short = soft.copy()
    for c in (0.7, 1.5, 2.3):
        short[int(c * FS):int(c * FS) + FS // 5] += 0.05 * np.sin(2 * np.pi * 300 * t[:FS // 5])
    for what, x, y in (("a tone jumping between 1,100 and 1,400 Hz every 30 ms, against noise", jump, like(1000.0, 1550.0, jump)),
                       ("a tone gliding from 1,500 to 3,000 Hz every 0.25 s, against noise", glide, like(1500.0, 3000.0, glide)),
                       ("three 0.2 s tones at 300 Hz in soft noise, against the noise", short, soft)):
        assert run(what, both(x), both(y))[TONES[0]] > 1.0, what
    print("selfcheck passed")


if __name__ == "__main__":
    mode, rest = sys.argv[1], sys.argv[2:]
    if mode == "selfcheck":
        selfcheck()
    elif mode == "all":
        every(rest[0] if rest else "11")
    elif mode == "find":
        find(rest[0], rest[1] if len(rest) > 1 else "11", int(rest[2]) if len(rest) > 2 else 15, *[float(v) for v in rest[3:5]])
    elif mode == "through":
        through(rest[0], rest[1], int(rest[2]) if len(rest) > 2 else 12)
