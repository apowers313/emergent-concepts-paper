"""Can the resonance peaks of the mouth be read apart from the overtones of the voice, and do they then
carry the vowel?  A trial on the 80 labeled sentences; neither method is used by the page.
Run:  python3 try_resonance_peaks.py     Writes resonance-peaks-trial.json, which add_event_sections.py quotes.  Two ways of finding the peaks are
compared with the page's own "channels that stand out most" (which found overtones):
  smooth -- the spectrum averaged over a width a little more than the spacing of the overtones, then the
            lowest peaks picked;
  fit    -- an all-pole fit to the wave (linear prediction), a standard engineering method, as a ceiling."""
import json
import sys
from multiprocessing import Pool

import numpy as np
from scipy import signal
from scipy.linalg import solve_toeplitz

import make_audio_examples as M
import make_audio_tests as T

FS = M.FS
NFFT = 1024
FREQ = np.fft.rfftfreq(NFFT, 1 / FS)


def pitch_of(x):
    """Repetition rate of a stretch of the wave, 70 to 400 Hz, or None."""
    x = x - x.mean()
    if len(x) < 400:
        return None
    r = signal.correlate(x, x, "full")[len(x) - 1:]
    lo, hi = int(FS / 400), min(int(FS / 70), len(r) - 1)
    k = lo + int(np.argmax(r[lo:hi]))
    return FS / k if r[k] > 0.3 * r[0] else None


def smooth_peaks(x, f0):
    """Lowest three peaks of the spectrum after averaging over 1.3 times the overtone spacing."""
    frames = [x[i:i + 400] * np.hanning(400) for i in range(0, max(len(x) - 400, 1), 80)]
    if not frames:
        return None
    P = np.mean([np.abs(np.fft.rfft(f, NFFT)) ** 2 for f in frames], 0)
    P = P * (FREQ + 50.0) ** 2 / 1e6                                 # lift the highs, which a voice lets fall away
    width = max(int(round(1.3 * (f0 or 150.0) / (FS / NFFT))), 3)
    S = 10 * np.log10(np.convolve(P, np.hanning(width + 2)[1:-1] / np.hanning(width + 2)[1:-1].sum(), "same") + 1e-12)
    band = (FREQ >= 200) & (FREQ <= 3600)
    idx = np.nonzero(band)[0]
    pk = [i for i in idx[1:-1] if S[i] >= S[i - 1] and S[i] > S[i + 1]]
    out = []
    for i in pk:
        if not out or FREQ[i] - out[-1] >= 250:
            out.append(FREQ[i])
        if len(out) == 3:
            break
    return out


def fit_peaks(x):
    """Resonances from an all-pole fit of order 12 to the wave below 5,000 Hz."""
    y = signal.resample_poly(x, 5, 8)                                # 16,000 to 10,000 samples a second
    y = np.append(y[0], y[1:] - 0.97 * y[:-1]) * np.hamming(len(y))
    r = signal.correlate(y, y, "full")[len(y) - 1:len(y) + 12]
    if r[0] <= 0:
        return None
    try:
        a = solve_toeplitz(r[:12], r[1:13])
    except Exception:
        return None
    roots = np.roots(np.concatenate([[1.0], -a]))
    roots = roots[np.imag(roots) > 0.01]
    f = np.angle(roots) * 10000 / (2 * np.pi)
    bw = -np.log(np.abs(roots)) * 10000 / np.pi
    return sorted(f[(f > 200) & (f < 3600) & (bw < 500)])[:3]


def three(v, fill=(500.0, 1500.0, 2500.0)):
    v = list(v or [])
    return [float(np.log2(v[i])) if i < len(v) else float(np.log2(fill[i])) for i in range(3)]


def one(job):
    voice, n = job
    x, phones = T.sentence(voice, n)
    out = []
    for a, b, p in phones:
        if p not in T.VOWELS or b - a < 0.05:
            continue
        i0, i1 = int(a * FS), int(b * FS)
        q = (i1 - i0) // 4
        whole, first, last = x[i0:i1], x[i0:i0 + 2 * q], x[i1 - 2 * q:i1]
        f0 = pitch_of(whole)
        tok = {"vowel": p, "sentence": n}
        for name, fn in (("smooth", lambda s: smooth_peaks(s, f0)), ("fit", fit_peaks)):
            mid = three(fn(whole))
            tok[name + "2"] = mid[:2]
            tok[name + "3"] = mid
            tok[name + "move"] = three(fn(first))[:2] + three(fn(last))[:2] + [float(np.log2(b - a))]
            if f0:                                                    # relative to the voice's own pitch, to allow for the talker
                tok[name + "3rel"] = mid + [float(np.log2(f0))]
            else:
                tok[name + "3rel"] = mid + [float(np.log2(150.0))]
        out.append(tok)
    return voice, out


if __name__ == "__main__":
    with Pool(12) as pool:
        rows = pool.map(one, [(v, n) for v in ("slt", "bdl") for n in range(1, 41)])
    res = {}
    for voice in ("slt", "bdl"):
        toks = [t for v, r in rows if v == voice for t in r]
        res[voice] = {k: T.tell_apart(toks, k)["right"] for k in ("smooth2", "smooth3", "smoothmove", "fit2", "fit3", "fitmove", "fit3rel")}
        res[voice]["blind"] = T.tell_apart(toks, "fit2")["by_picking_blindly"]
        res[voice]["n"] = len(toks)
    both = [dict(t, sentence=t["sentence"] + (100 if v == "bdl" else 0)) for v, r in rows for t in r]
    res["both voices together"] = {k: T.tell_apart(both, k)["right"] for k in ("smooth2", "smoothmove", "fit2", "fit3", "fitmove", "fit3rel")}
    res["both voices together"]["n"] = len(both)
    json.dump(res, open(M.HERE + "/resonance-peaks-trial.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
